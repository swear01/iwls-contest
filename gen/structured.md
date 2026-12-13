# structured family (ex280–ex299): notes

Generator: `python3 gen/structured.py --out seeds/structured` (helpers in `gen/structured_lib.py`).
Every variant is simulated on the full input domain against `ref/exNNN.py` before it is
written; per bench the raw Pareto front and the ABC-post-pass Pareto front are registered
through `scripts/verify_seed.py` (`&cec` vs truth).  Variant names: plain = hand structure only;
`+abcg/+abca/+abcag/+abcds` = ABC post-pass on that structure (`&dch;&if -g` depth,
`&if -K4 -a;&mfs;&dc2` area, area-then-depth, `&deepsyn -T60`).  CA `ca_stageK+T` /
`ca_firstKc+…` variants use ABC *inside* the structure (one k-round block optimized once and
instantiated n/k times; first k rounds collapsed to SOP), so they are labelled with `+`.

## Results (best per depth; score = BRIEF formula vs `data/vbs_fronts.tsv`)

| bench | VBS (shallow..deep) | hand-only front | with ABC post-pass (best few) | score hand / all / ABC-generic |
|---|---|---|---|---|
| ex280 | 168@12..109@22 | 532@15 170@18 164@20 160@22 126@26 | 390@14 161@16 160@22 112@24 … | 36 / 52 / 3 |
| ex281 | 205@12..118@28 | 724@15 222@18 186@20 178@22 131@30 | 568@14 403@15 198@16 196@17 … | 42 / 60 / 2 |
| ex282 | 298@12..126@30 | 714@15 235@18 202@20 194@22 150@30 | 541@14 215@16 208@17 202@20 … | 47 / 58 / 2 |
| ex283 | 258@13..144@28 | 964@17 233@20 218@22 164@32 | 601@15 235@17 233@20 218@22 … | 35 / 53 / 1 |
| ex284 | 344@13..149@30 | 961@17 265@20 247@22 225@24 162@36 | 839@16 803@17 253@18 241@19 … | 45 / 56 / 1 |
| ex285 | 193@10..154@13 | 279@13 223@19 222@20 179@21 | 259@13 246@14 186@16 167@18 | 14 / 15 / 0 |
| ex286 | 212@11..173@19 | 258@12 234@14 210@18 | 271@11 244@12 221@13 188@14 | 64 / 86 / 1 |
| ex287 | 230@11..194@15 | 264@14 198@18 | 255@13 197@16 | 18 / 38 / 0 |
| ex288 | 264@11..232@16 | 315@12 291@14 264@18 | 338@11 296@12 287@13 239@14 | 67 / 91 / 0 |
| ex289 | 310@11..244@14 | 348@12 324@14 276@16 | 370@11 320@12 269@14 | 56 / 83 / 0 |
| ex290 | 2956@12..2868@17 | 594@13 553@14 | 553@13 504@14 502@15 | 380 / 416 / 11 |
| ex291 | 4820@13..4478@20 | 692@13 589@14 | 607@13 566@14 565@15 563@16 | 764 / 807 / 5 |
| ex292 | 6100@13..5557@18 | 739@13 627@14 | 651@13 604@14 602@15 | 901 / 951 / 0 |
| ex293 | 7070@13..6849@14 | 786@13 661@14 | 707@13 649@14 | 968 / 1028 / 0 |
| ex294 | 8975@14..8383@27 | 836@13 705@14 | 750@13 692@14 690@15 | 1215 / 1241 / 19 |
| ex295 | 7887@13..1573@172 | 1440@84 | 4584@60 4385@62 2179@63 1744@65 … | 22 / 51 / 14 |
| ex296 | 8188@14..6217@27 | 1480@91 | 2828@60 1403@63 1320@64 1257@65 … | 0 / 0 / 28 |
| ex297 | 37858@15..4757@189 | 1960@98 | 5275@73 5204@74 2821@75 2731@76 … | 50 / 93 / 12 |
| ex298 | 40069@16..21553@34 | 2006@105 | 3820@70 3616@71 2416@72 2308@73 … | 0 / 0 / 32 |
| ex299 | 153970@17..15410@116 | 2560@112 | 6351@84 3682@85 3632@86 3097@87 … | 39 / 189 / 11 |

Mean over the 20 benches (BRIEF formula, uncapped): hand-only 238, with post-pass 268, ABC generic 7.
Full fronts: `seeds/structured/tmp/summary.txt` (regenerate with `python3 seeds/structured/tmp/summary.py`).

ABC generic seeds (`run/abc/points.tsv`) are 3–60x larger on every bench of this family (e.g.
ex299 149713@30, ex290 4498@22, ex285 965@22).

## What the structures are

* **ex280–284 prefix parity.** `pp_K1_K2_M`: prefix XOR p (Sklansky / Kogge-Stone / Brent-Kung /
  per-output timing-driven trees / ripple), mux select, second prefix XOR of the selected bits,
  MAJ with the deep prefix entering last.  `pq_*`: the second prefix XOR of parity-selected bits is
  a *quadratic* GF(2) form in x; a Dickson reduction writes it as XOR_j U_j·V_j ⊕ L with linear
  U, V, L (AND of two parities), which is 2–3 levels shallower than mux-then-prefix but 3x the ANDs.
  Remaining gap to VBS depth 12–13 is the wide XOR (an 11–16-term parity costs 8 levels).
* **ex285–289 butterflies.** Plain stage-by-stage swap networks cost 4 levels per stage (control
  is a data wire XOR a key).  Two tricks bring them to 12–14:
  - push the key XOR down through earlier mux stages (`Pusher`/`Spec`: cofactor the shallow
    function on the deepest mux select), so each stage costs 2 levels; the first stage of a
    self-controlled swap folds into a directional sort `MAJ(a, b, key)` (ex286/288/289);
  - ex289: the final index permutation `out[o] = word[o ^ m]` commutes with every butterfly stage
    except its own bit, where it becomes `control ^ m_b`, so it vanishes into the controls
    (`bf_merged_*`).  ex285: the c1 lane swap is the same as XOR-ing c1 into all first-stage
    switches; the c0 bit swap is cofactored through the last mux.
  - ex287 lanes use thermometer code (OR, AND), min/max = AND/OR, so a compare-exchange is
    `MAJ(a, b, ±cond)`.
* **ex290–294 rotations + chi.** Three shifters as log barrel (LSB- or MSB-first), one-hot
  decoded 16:1 mux, or radix-4 (two one-hot 4:1 levels).  Radix-4 gives depth 13 at ~600–840
  ANDs; barrel gives depth 14 at ~550–710.  VBS is 2900–9000 ANDs, so these are the big wins.
  Depth 12 (only ex290 has a VBS point there) would need the 16:1 shifter at depth 6; L⊕R and
  C land at 9, q at 10, chi at 13.
* **ex295–299 2-bit-cell CA.** `ca_unroll_*` = n literal rounds (20 ANDs per pair per round,
  7 levels/round).  `ca_stageK+T` = one K-round block optimized by ABC and instantiated
  (≈5.6–6 levels/round, ≈17 ANDs/pair/round for the area script).  `ca_firstKc+stageK+T` =
  first K0 rounds collapsed to SOP as functions of x (keys equal state there: 2 rounds 793@9 instead of
  301@12 for n=14), then staged.
  Analysis that did *not* pay off: dynamics have long transients and many periods (no
  R^n = R^r shortcut); ANF degree 11–12; collapsing k ≥ 3 interior rounds explodes (k=3 cone
  6408 ANDs); whole-circuit `&if -g`/`&sopb`/`&dsdb` only reach ~5.5 levels/round.
  Invariant found (true after round 1): if pair i is complementary and pair i+1 is equal, then
  lo_i = x0[2i] ⊕ lo_{i+1}.  Only 8 of 64 local patterns are excluded, too few to shorten a round.
  Odd n (ex296, ex298): VBS only has points at depth ≤ 27 / ≤ 34 (BDD/SOP-like), far below the
  ~5.5 levels × n rounds of any round-structured circuit, so these two score 0 here.

## Open issues
* ex296/ex298 (odd n CA): VBS front ends at depth 27/34; our round-structured seeds start at
  depth 60+, so they score 0.  The ABC generic `m`/`f` seeds (28/32) remain the better choice there.
* ex285/ex287: shallowest seeds are at depth 13 against VBS depth 10–11.  Each switch control
  depends on the previous stage's select; to go lower the controls (10–12 input functions)
  would have to be collapsed.
* ex280–284: depth 14–16 against VBS 12–13.  The width-12–16 parity inside q costs 8 levels by
  itself; the quadratic form gives depth but costs 3x the ANDs.
* ex290 has no depth-12 seed (VBS 2956@12); the rotation datapath bottoms out at 13.
* CA mid-depth (ex295 31–59, ex297 36–72, ex299 38–83): nothing there; ~5.5 levels per round
  is the floor found so far.
* `&deepsyn -T300` on the smallest rotation/CA seeds gave only 1–3% more; the GPU stage
  should do the rest of the area work.
