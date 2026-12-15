#!/usr/bin/env python3
"""Arithmetic dot/FMA architectures for ex250 / ex254 (portable: python3 + yosys + abc).

  python3 gen/seed7/dotarch.py BENCH FRONT BACK OUT.aig
  Set ADDER=ks for Kogge-Stone adders. Also writes OUT.v.

FRONT (how the signed sum magnitude is formed):
  tc   two's-complement signed add of the two aligned terms, then conditional negate (abs)
  sm   sign-magnitude: P+Q, P-Q, Q-P computed in parallel, comparator picks; sign separate
  lza  (sm) + exponent predicted from the operands' own leading positions (max lead / lead+1
       for effective add; full LOD only on the effective-subtract path)
BACK (normalise + RNE):
  lod  leading-one -> log barrel shift -> guard/sticky -> 7-bit increment of {exp,mant}
  win  per-window speculative rounding: for each lead position i the rounded code is a
       3-bit increment of mag[i-1:i-3] with only that window's guard/sticky; one-hot select
"""

import argparse
import os
import subprocess
import tempfile
from pathlib import Path


def front_terms(bench):
    if bench == "ex250":
        # two E2M1 products in quarter units; signs
        return (
            """
  function [3:0] dm; input [3:0] n; begin dm = {n[2:1]==0 ? 2'b00 : n[2:1]-2'd1, (n[2:1]!=0), n[0]}; end endfunction
  // dm = {E[1:0], M[1:0]} ; value(half) = M << E
  wire [3:0] da=dm(x[3:0]), db=dm(x[7:4]), dc=dm(x[11:8]), dd=dm(x[15:12]);
  wire [3:0] m1 = da[1:0]*dc[1:0];  wire [2:0] e1 = da[3:2]+dc[3:2];
  wire [3:0] m2 = db[1:0]*dd[1:0];  wire [2:0] e2 = db[3:2]+dd[3:2];
  wire [NB-1:0] P = {{(NB-4){1'b0}}, m1} << e1;
  wire [NB-1:0] Q = {{(NB-4){1'b0}}, m2} << e2;
  wire sp = x[3]^x[11], sq = x[7]^x[15];
  wire nan = 1'b0;
""",
            9,
        )
    else:
        return (
            """
  function [3:0] dm; input [3:0] n; begin dm = {n[2:1]==0 ? 2'b00 : n[2:1]-2'd1, (n[2:1]!=0), n[0]}; end endfunction
  wire [3:0] da=dm(x[3:0]), db=dm(x[7:4]);
  wire [3:0] m1 = da[1:0]*db[1:0];  wire [2:0] e1 = da[3:2]+db[3:2];
  wire [NB-1:0] P = {{(NB-4){1'b0}}, m1} << ({1'b0,e1}+4'd7);
  wire [3:0] ce = x[14:11];
  wire [3:0] cm = {ce!=0, x[10:8]};
  wire [3:0] cs = (ce==0) ? 4'd0 : ce-4'd1;
  wire [NB-1:0] Q = {{(NB-4){1'b0}}, cm} << cs;
  wire sp = x[3]^x[7], sq = x[15];
  wire nan = &x[14:8];
""",
            18,
        )


def front(kind):
    if kind == "tc":
        return """
  wire signed [NB+1:0] T = (sp ? -$signed({2'b0,P}) : $signed({2'b0,P})) + (sq ? -$signed({2'b0,Q}) : $signed({2'b0,Q}));
  wire neg = T[NB+1];
  wire [NB+1:0] Tn = -T;
  wire [NB-1:0] mag = neg ? Tn[NB-1:0] : T[NB-1:0];
"""
    # sm and lza share the sign-magnitude datapath
    return """
  wire [NB:0] S = {1'b0,P} + {1'b0,Q};
  wire [NB:0] D1 = {1'b0,P} - {1'b0,Q};
  wire [NB:0] D2 = {1'b0,Q} - {1'b0,P};
  wire gt = ~D1[NB];
  wire sub = sp ^ sq;
  wire [NB-1:0] mag = sub ? (gt ? D1[NB-1:0] : D2[NB-1:0]) : S[NB-1:0];
  wire neg = sub ? (gt ? sp : sq) : sp;
"""


def lead_onehot(nb, src="mag", name="ld"):
    s = f"  wire [{nb - 1}:0] {name};\n"
    for i in range(nb):
        hi = f"|{src}[{nb - 1}:{i + 1}]" if i + 1 <= nb - 1 else "1'b0"
        s += f"  assign {name}[{i}] = {src}[{i}] & ~({hi});\n"
    return s


def back(bench, kind, nb, lza=False):
    """mag (nb bits) -> code[7:0] (7-bit encoded + overflow), per bench rounding rule."""
    # unify: ex250 result = encode254(mag<<3) + 32 ; we write each bench directly
    s = ""
    if lza:
        # predicted lead: for effective add, lead in {max(lp,lq), +1}; exact LOD of P,Q is cheap
        s += lead_onehot(nb, "P", "lp") + lead_onehot(nb, "Q", "lq")
        s += f"""
  // add path: mag = P+Q, lead is either the higher operand lead L or L+1 -> two windows only
  wire [{nb - 1}:0] lpq = lp | lq;
  wire [{nb - 1}:0] lmax;
"""
        for i in range(nb):
            hi = f"|lpq[{nb - 1}:{i + 1}]" if i + 1 <= nb - 1 else "1'b0"
            s += f"  assign lmax[{i}] = lpq[{i}] & ~({hi});\n"
        s += f"""
  wire [{nb}:0] cand = {{lmax,1'b0}};      // lead+1 candidate
  wire up = |(cand[{nb - 1}:0] & mag);        // add carried into L+1
  wire [{nb - 1}:0] ldadd = up ? cand[{nb - 1}:0] : lmax;
"""
        s += lead_onehot(nb, "mag", "ldsub")
        s += f"  wire [{nb - 1}:0] ld = sub ? ldsub : ldadd;\n"
    else:
        s += lead_onehot(nb)
    if bench == "ex250":
        # top=i: exp field i+5 ; i>=3 round at bit i-4 ; i<3 exact
        rows = []
        for i in range(nb):
            if i < 3:
                m = {0: "3'd0", 1: "{mag[0],2'b0}", 2: "{mag[1:0],1'b0}"}[i]
                rows.append(f"ld[{i}] ? (7'd{(i + 5) << 3} | {{4'd0,{m}}}) : 7'd0")
            else:
                mant = f"mag[{i - 1}:{i - 3}]"
                g = f"mag[{i - 4}]" if i >= 4 else "1'b0"
                st = f"(|mag[{i - 5}:0])" if i >= 5 else "1'b0"
                rnd = f"({g} & ({st} | mag[{i - 3}]))"
                if kind == "win":
                    rows.append(
                        f"ld[{i}] ? ((7'd{(i + 5) << 3} | {{4'd0,{mant}}}) + {{6'd0,{rnd}}}) : 7'd0"
                    )
                else:
                    rows.append(None)
        if kind == "win":
            s += "  wire [6:0] code = " + " | ".join(f"({r})" for r in rows) + ";\n"
        else:
            # lod: barrel shift left to normalise, then round, then +rnd on 7 bits
            s += f"""
  reg [3:0] top; integer k;
  always @* begin top = 0; for (k=0;k<{nb};k=k+1) if (ld[k]) top = top | k; end
  wire [3:0] lz = 4'd{nb - 1} - top;
  wire [{nb + 2}:0] norm = {{mag,3'b0}} << lz;     // leading one at bit {nb + 2}
  wire [2:0] mt = norm[{nb + 1}:{nb - 1}];
  wire gd = norm[{nb - 2}];
  wire sk = |norm[{nb - 3}:0];
  wire rnd = gd & (sk | mt[0]);
  wire [6:0] code = {{top + 4'd5, mt}} + {{6'd0, rnd}};
"""
        s += """
  wire nz = |mag;
  assign y[6:0] = nz ? code : 7'd0;
  assign y[7] = nz ? neg : (sp & sq);
"""
        return s
    # ex254: shift=max(0,top-3); code = (shift<<3)+sig ; sat 0x7e ; nan 0x7f
    rows = []
    for i in range(nb):
        if i < 3:
            rows.append(f"ld[{i}] ? {{4'd0, mag[2:0]}} : 7'd0")
        elif kind == "win":
            mant = f"mag[{i - 1}:{i - 3}]"
            g = f"mag[{i - 4}]" if i >= 4 else "1'b0"
            st = f"(|mag[{i - 5}:0])" if i >= 5 else "1'b0"
            rnd = f"({g} & ({st} | mag[{i - 3}]))"
            rows.append(
                f"ld[{i}] ? (({{1'b0,7'd{(i - 2) << 3}}} | {{5'd0,{mant}}}) + {{7'd0,{rnd}}}) : 8'd0"
            )
    if kind == "win":
        s += "  wire [7:0] enc = " + " | ".join(f"({r})" for r in rows) + ";\n"
    else:
        s += f"""
  reg [4:0] top; integer k;
  always @* begin top = 0; for (k=0;k<{nb};k=k+1) if (ld[k]) top = top | k; end
  wire big = top >= 5'd3;
  wire [4:0] lz = 5'd{nb - 1} - top;
  wire [{nb + 2}:0] norm = {{mag,3'b0}} << lz;
  wire [2:0] mt = norm[{nb + 1}:{nb - 1}];
  wire gd = norm[{nb - 2}];
  wire sk = |norm[{nb - 3}:0];
  wire rnd = gd & (sk | mt[0]);
  wire [7:0] encb = {{top - 5'd2, mt}} + {{7'd0, rnd}};
  wire [7:0] enc = big ? encb : {{5'd0, mag[2:0]}};
"""
    s += """
  wire nz = |mag;
  wire [6:0] code = (enc > 8'd126) ? 7'd126 : enc[6:0];
  assign y[6:0] = nan ? 7'h7f : code;
  assign y[7] = nan ? 1'b0 : (nz ? neg : (sp & sq));
"""
    return s


def verilog(bench, fr, bk):
    terms, nb = front_terms(bench)
    return (
        f"module top(input [15:0] x, output [7:0] y);\n  localparam NB = {nb};\n"
        + terms
        + front(fr)
        + back(bench, bk, nb, lza=(fr == "lza"))
        + "endmodule\n"
    )


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("bench", choices=("ex250", "ex254"))
    ap.add_argument("front", choices=("tc", "sm", "lza"))
    ap.add_argument("back", choices=("lod", "win"))
    ap.add_argument("out", type=Path, help="output AIG file")
    args = ap.parse_args()
    out = args.out.resolve()
    if out.suffix != ".aig":
        ap.error("output must have the .aig extension")
    out.parent.mkdir(parents=True, exist_ok=True)
    v = verilog(args.bench, args.front, args.back)
    # The measured default seeds include the ABC pass inside synth.
    synth = "synth -flatten -top top"
    if os.environ.get("ADDER") == "ks":
        synth += " -run :fine; techmap -map +/techmap.v -map +/choices/kogge-stone.v; opt -fast"
    script = (
        f"read_verilog t.v; {synth}; "
        "abc -g AND; opt_clean; aigmap; clean -purge; write_aiger -zinit t.aig"
    )
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / "t.v").write_text(v)
        subprocess.run(["yosys", "-q", "-p", script], cwd=td, check=True)
        out.with_suffix(".v").write_text(v)
        out.write_bytes((Path(td) / "t.aig").read_bytes())
    print(out)


if __name__ == "__main__":
    main()
