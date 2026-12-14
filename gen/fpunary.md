# fpunary — semantic seeds for 16-bit unary float functions (ex200–ex239)

`python3 gen/fpunary.py --out seeds/fpunary` regenerates and registers every seed
(`--bench exNNN ...`, `--variants fam/spec ...`, `--posts ...`, `--dry`, `-j`).
Helpers: `gen/fpunary_abc.py` (ABC synthesis of *derived sub-domain tables*, AIGER embed),
`gen/fpunary_model.py` (ref tables, formats), `gen/fpunary_report.py` (raw score vs VBS / ABC generic).
Every circuit is simulated on all 65536 inputs against `ref/exNNN.py` before `verify_seed.py`.
Sources are `fpunary/<family>/<spec>[+post]`; the first batch (power functions only) was
registered under the older names `fpunary/<core>-<fe>-<mode>[+post]` (same structures as `pow/...`).

## Structures

All designs share a front end (s, e, m decode, `z = m != 0`) and a back end: an `Fe` table of
(e, s, [z, carry]) gives the constant word for special binades (NaN, ±inf, 0, saturation) plus
select lines, and the result is `sel ? datapath : const`.  Tables are always small *derived*
functions (a core of the mantissa, or of the exponent); they are synthesized by ABC and the ABC
script is part of the variant name.

* **pow/** (1/x, x², √x, 1/x², 1/√x, x³, ∛x, x⁻³, 1/∛x).  Verified decomposition:
  `out = Fe(s, e, c_hi, z[, t]) ∘ Core(m, (e-bias) mod k)`, where Core gives the significand
  field and a 0–3 exponent carry c_hi taken from a reference binade per residue class.
  For every bench except ex236 the exponent/special path depends only on (s, e, c_hi, z).
  ex236 (x³ fp16) needs one extra comparator feature m ≥ 266 for the binade that rounds up into
  the smallest normal.
  Core realisations: ABC table (`sop`, `sopr`, `mux` = BDD muxes, `bal`, `deep` = &deepsyn),
  **bipartite** `bipXY` = T1(x0,x1) + T2(x0,x2) + corr(m) with a carry-save + prefix adder
  (x0 = top X bits including the residue, corr ≥ 0 is the small exact residual), and **arith**
  for x²: a Dadda squarer, with the round-to-nearest-even sticky read from the trailing zeros of S
  (P mod 2^k = 0 ⇔ S mod 2^⌈k/2⌉ = 0), then normalise and round.
  `ser`: Fe takes c_hi.  `par`: one Fe per c_hi value, muxed by c_hi (shallower).
* **exp2/** `kK-adder-tab`.  For p = e-bias ∈ [-K, PA], a barrel shifter forms |x| as fixed point
  with M+K fraction bits: I is the integer part, f the fraction.  Mantissa and carry come from
  T(s ? -f : f), the 2^frac table on M+K bits (derived from the ref; grid points that cannot
  occur are don't-cares).  The exponent is bias+I+c for s=0 and bias−I−[f≠0]+c for s=1, and the
  result is 0 when that exponent is ≤ 0.  Binades with |x| < 2^-K use per-binade m-tables.
  T may be `bipXY`.
* **log/** `small-adder-ptab-gG-tab`.  log_b x = p·K + L(m) in fixed point:
  V = p·Kq (log2: concatenation; ln/log10: shift-add `arith` or an exponent table `table`) + floor(L·2^Q).
  |R| is the one's complement for p < 0.  Then leading-one normalisation and round-half-up on the
  floored value; this is exact because the results are irrational or integers, so there are no
  ties.  `fx` keeps p ∈ {0,−1} in the datapath with wider Q.  `tab` uses per-binade tables for them.
  For ln/log10 with binary32/binary64 double rounding, the remaining ≤ 5 mismatching inputs are
  fixed with exact-match patches (`exc=` in the log).
* **win/** (exp, exp10, sinh, tanh, sigmoid, sin, tan).  Binades are classified as constant,
  identity, NaN/inf, or live.  Live binades are distinct in the low b exponent bits, so the core
  is a table of (m, e[0:b], [s]).  For odd functions (sin, tan, sinh, tanh, checked bitwise) the
  core only covers s = 0 and returns a sign-flip bit.  `bipXY` applies the bipartite core to that
  table, with the binade bits in x0.  This works because the output word read as an integer is
  close to piecewise-linear in m.

Post-passes (separate variants `+post`): `dch`/`syn` (area, &dch/&synch2 + &if + &mfs) and
`dg`/`sg` (delay: &dch/&synch2 + `&if -g` SOP balancing).

Extra knobs in the variant name: a trailing `r` on a `bipXY` core script selects a ripple final
adder instead of the prefix adder (`pow/bip34r-sop-ser`; helps the bf16 cores, costs depth), and a
sixth `log/` field `q<n>` shaves n fraction bits off the fixed-point datapath
(`log/fx-ripple-table-g0-bip44m-q3`), which is the dominant cost of the log core table but only
worth ~2.5% end to end because ABC's shared synthesis is not linear in the number of table outputs.
That verdict was measured on `sop`/`tab` smalls without the mux script; with an muxed table it does
pay on bf16 too: ex205 `log/fx-ripple-arith-g2-mux` 2076 raw (`+dch`) → 1906 with `-q3` (−8.2%),
and 1794@69 after the area head + depth map (the old `tab-prefix-table-g3-sop+syn` chain stopped at
1788@70 with 4564@27 in the mid range).  Note `bipXY` needs `a0+a1 <= M-1`: on bf16 (M=7)
`bip34` is bit-identical to `sop` and `bip44`/`bip55` raise `negative shift count`.

A `bipXY` core also takes a sub-table script letter: `bipXYm` builds T1/T2/corr with BDD muxes
(instead of plain SOP), `bipXYb` with `&sopb`, `bipXYd` with `&deepsyn`.  The default variant lists
only cover `bip22`/`bip23` (bf16) and `bip33`/`bip34`/`bip35`/`bip44` (fp16).  Sweeping the full grid
`a0 in 2..4, a1 in 3..5, mod in {"", m}, mode in {ser, par}` plus `bipXYmr` (seeds/sweep3,
2026-12-15) finds a better split than the defaults on most power benches.  Raw seed, best
non-default vs the best default variant, both after their own `+syn`: ex217 453 -> 392 (`bip24`,
15.6%), ex238 1410 -> 1278 (`bip34m`, 11.0%), ex234 1165 -> 1072 (`bip34m`, 8.7%), ex236 1191 ->
1117 (`bip43m`, 6.6%), ex239 1755 -> 1703 (`bip44m`, 3.1%), ex218 432 -> 420, ex212 237 -> 232,
ex216 376 -> 367; ex213/ex219/ex237 are unchanged or slightly worse on the raw seed.  The
end-to-end gain is far smaller because the `&dch; &deepsyn` head re-synthesizes the core anyway:
see `seeds/sweep3/RESULTS.md`.

## Tried, not kept
* Window tables for exp/sinh/tanh/exp2 with plain SOP: no gain over generic `collapse` (same function).
* `logf` (shift predicted from the exponent + 1-bit fix, per-binade tables for p ∈ {0,−1}): bigger and
  not shallower after `dg` than `log/fx` (left in the code, not in the defaults).
* Arithmetic exponent path for pow (affine G(e) + carry adder + flag table): no gain, and it was
  fragile on boundary binades (removed).
* `&ttopt` asserts on these tables; `&deepsyn` helps bf16 cores (7–9 inputs) by about 25%, but it
  is slow on fp16 cores.

## Results (raw seeds, before the GPU stage)

Score = BRIEF formula on raw seeds.  `abc_score` = ABC generic seeds (run/abc/points.tsv), `both` =
ours together with ABC.  Source: `python3 gen/fpunary_report.py` (2026-12-13; 1775 fpunary points
registered, all &cec-equivalent).

| bench | vbs_min | abc_score | ours_score | both | best_small(ours) | best_shallow(ours) | best_src |
|---|---|---|---|---|---|---|---|
| ex200 | 1055@70 | 19.2 | 30.3 | 30.3 | 4755@22 | 6561@15 | fpunary/win/mux-sop |
| ex201 | 535@48 | 17.2 | 52.3 | 52.3 | 822@35 | 1185@20 | fpunary/exp2/k3-prefix-bip33+dch |
| ex202 | 1030@78 | 16.0 | 23.9 | 23.9 | 4480@21 | 7254@15 | fpunary/win/mux-sop |
| ex203 | 1022@90 | 20.5 | 28.9 | 34.9 | 1889@94 | 3299@33 | fpunary/log/fx-prefix-arith-g1-sop+syn |
| ex204 | 529@60 | 7.6 | 56.7 | 56.7 | 782@35 | 1184@18 | fpunary/log/fx-prefix-arith-g0-sop+syn |
| ex205 | 951@70 | 14.9 | 27.4 | 30.6 | 1901@107 | 3026@31 | fpunary/log/fx-prefix-arith-g1-sop+syn |
| ex206 | 7892@358 | 16.5 | 25.6 | 25.6 | 38786@24 | 39178@18 | fpunary/win/sop-sop |
| ex207 | 7402@334 | 14.0 | 18.3 | 20.1 | 52705@24 | 53560@19 | fpunary/win/sop-sop |
| ex208 | 1688@26 | 18.8 | 38.2 | 38.2 | 3064@37 | 3432@14 | fpunary/win/bip33-sop+syn |
| ex209 | 385@43 | 22.8 | 47.7 | 47.7 | 835@16 | 1150@12 | fpunary/win/mux-sop+syn |
| ex210 | 1887@20 | 8.7 | 52.7 | 52.7 | 2776@18 | 4682@14 | fpunary/win/mux-sop+syn |
| ex211 | 154@26 | 40.0 | 59.3 | 59.3 | 230@20 | 317@9 | fpunary/pow/bip23-sop-ser+syn |
| ex212 | 137@38 | 34.0 | 56.0 | 56.0 | 237@26 | 354@9 | fpunary/pow/bip23-sop-ser+syn |
| ex213 | 151@27 | 30.3 | 55.0 | 55.0 | 244@19 | 373@10 | fpunary/pow/bip23-sop-ser+syn |
| ex214 | 172@45 | 32.4 | 56.9 | 56.9 | 286@31 | 369@9 | fpunary/deep-deep-ser |
| ex215 | 188@65 | 28.7 | 61.6 | 61.6 | 320@32 | 480@9 | fpunary/deep-deep-ser |
| ex216 | 228@27 | 21.8 | 56.0 | 56.0 | 348@33 | 473@9 | fpunary/deep-deep-ser |
| ex217 | 257@76 | 13.5 | 42.0 | 42.0 | 439@39 | 832@17 | fpunary/deep-deep-ser |
| ex218 | 244@51 | 28.3 | 57.4 | 57.4 | 344@43 | 527@9 | fpunary/deep-deep-ser |
| ex219 | 292@97 | 14.3 | 40.6 | 40.6 | 493@35 | 774@17 | fpunary/deep-deep-ser |
| ex220 | 2212@203 | 14.2 | 27.4 | 27.4 | 12238@24 | 25397@18 | fpunary/win/mux-sop+syn |
| ex221 | 1487@241 | 17.2 | 35.2 | 35.8 | 4122@44 | 6332@25 | fpunary/exp2/k3-prefix-bip44+syn |
| ex222 | 2379@297 | 20.0 | 28.6 | 28.6 | 11836@25 | 25477@18 | fpunary/win/mux-sop+syn |
| ex223 | 2601@89 | 22.8 | 27.4 | 38.4 | 5508@105 | 6273@39 | fpunary/log/fx-prefix-arith-g0-bip44+dch |
| ex224 | 2055@64 | 16.6 | 42.4 | 42.4 | 4162@41 | 7065@21 | fpunary/log/fx-prefix-arith-g0-bal+syn |
| ex225 | 2537@81 | 13.9 | 26.7 | 32.0 | 6535@100 | 9734@34 | fpunary/log/fx-prefix-arith-g0-bip44+dch |
| ex226 | 6661@431 | 19.5 | 27.3 | 27.3 | 38044@28 | 58285@18 | fpunary/win/mux-sop |
| ex227 | 8806@333 | 21.4 | 28.3 | 28.3 | 49421@29 | 63025@18 | fpunary/win/mux-sop |
| ex228 | 4003@39 | 21.5 | 48.4 | 48.4 | 7112@35 | 13769@16 | fpunary/win/bip33-sop+syn |
| ex229 | 1720@64 | 20.6 | 56.5 | 56.5 | 3190@34 | 7935@16 | fpunary/win/bip33-sop+syn |
| ex230 | 5237@43 | 25.1 | 57.7 | 57.7 | 7666@27 | 17132@17 | fpunary/win/mux-sop |
| ex231 | 866@34 | 30.2 | 73.2 | 73.2 | 891@29 | 1587@13 | fpunary/pow/bip34-sop-par+syn |
| ex232 | 362@45 | 17.5 | 61.7 | 61.7 | 517@37 | 1908@13 | fpunary/pow/arith-sop-par+syn |
| ex233 | 483@128 | 21.1 | 51.5 | 51.5 | 1115@27 | 2404@14 | fpunary/pow/bip34-sop-ser+syn |
| ex234 | 670@88 | 28.8 | 57.0 | 57.0 | 1165@29 | 2004@13 | fpunary/pow/bip34-sop-ser+syn |
| ex235 | 819@59 | 25.1 | 64.2 | 64.2 | 1269@26 | 2273@14 | fpunary/pow/bip34-sop-par+syn |
| ex236 | 695@76 | 26.1 | 55.6 | 55.6 | 1191@35 | 2095@13 | fpunary/pow/bip34-sop-ser+syn |
| ex237 | 812@62 | 15.7 | 50.9 | 50.9 | 1391@33 | 3292@18 | fpunary/pow/bip44-sop-par+syn |
| ex238 | 817@82 | 31.4 | 54.4 | 54.4 | 1410@32 | 2235@13 | fpunary/pow/bip44-sop-ser+syn |
| ex239 | 1190@30 | 7.5 | 43.5 | 43.5 | 1755@34 | 3509@17 | fpunary/pow/bip44-sop-ser+syn |

Takeaways:
* Ours beats the ABC generic seeds on all 40 benches.  The biggest gains are the fp16 power
  functions (bipartite cores: ex231 1/x 891@29 vs VBS 866; the ex232 squarer 517@37), exp2/log2
  (ex201 52 vs 17, ex204 57 vs 8), and the fp16 tanh/sigmoid/sinh window-bipartite cores.
* The `win/` decomposition gives little or no gain on bf16 sin/tan (ex206/207) and fp16
  sin/tan/exp/exp10 (ex220/222/226/227): a window table is still a table over (m, e[0:b]), so it
  lands at roughly the generic collapse of an odd-symmetric or smaller domain.  That is a statement
  about **this decomposition**, not about the functions: the VBS solves ex206 with 7,892 AND at
  level 358, and that circuit shares internal nodes 9.4x across its output cones (top level holds
  ~293 nodes), i.e. it is a range-reduction + polynomial datapath, while our 31,198-AND level-29
  point shares 1.4x and has 1,051 nodes by level 3, i.e. it is a decoder/table.  Closing that 4x
  needs a real range-reduction front end and a multiplier-based evaluator, which no family here
  implements yet.  ln/log10 are deep: the best small points are at depths 94–107, and only the
  `+dg`/`+sg` posts reach about 31–39.
* bf16 power functions stay at about 1.5x VBS.  VBS there is very strong (137–292 ANDs).
* ex223 `log/tab-*` failed self-check (34 double-rounding mismatches > patch limit) and was not registered.

