# dotfma (ex250–254): see shared notes below (same file as gen/intarith.md)

Regenerate + verify + register (deterministic; ~70 s on GPU host B, nice 10, ≤8 procs):

    python3 gen/intarith.py --out seeds/intarith     # ex255..ex279
    python3 gen/dotfma.py   --out seeds/dotfma       # ex250..ex254
    python3 gen/intarith_score.py --points seeds/points.tsv --src-prefix intarith/   # brief score formula

Flags: `--no-verify`, `--no-polish`, `--all` (keep every variant, not only the Pareto front), `--only SUBSTR`.
Each generator builds all variants, self-checks them against the full truth domain by bit-parallel simulation
(intarith also cross-checks its spec against `ref/exNNN.py`), keeps the (depth, AND) Pareto front, runs the ABC
post-pass, drops points deeper than the deepest VBS depth (always keeping the shallowest raw seed and the
shallowest overall) and registers survivors with `scripts/verify_seed.py`. 361 seeds were registered; all passed `&cec`.

## Structures
* **Bit heap** (`BitHeap`): handles signed weights by turning a negative bit into its complement plus a constant
  (that gives modified Baugh-Wooley for free, and sign extension for Booth). Compression trees: Dadda, Wallace,
  carry-save array, and timing-driven three-greedy (`tdm`, a half adder when 3 bits remain). Full adder: 7-AND area
  form or 8-AND depth form. The latest-arriving input always goes to the short (c) path.
* **Final adders**: ripple, Sklansky, Kogge-Stone, Brent-Kung, ripple-low/prefix-high hybrids, and
  **`arrN`/`arrcN`**, an arrival-time-aware prefix adder. Each carry picks the cheapest split C[m]∘G[m+1..i] that
  stays within (minimum achievable depth + N); `arrc` also keeps the carry-out at minimum depth, for the comparators.
  `arr0` sits on almost every shallow multiplier and square point.
* **Multipliers**: plain AND partial products (unsigned or BW-signed) vs radix-4 Booth. Booth never reached the
  front: the encoder costs about 3 levels and only saves one Dadda stage. **Square**: folded i≤j PPs (x_i at col 2i,
  x_i x_j at col i+j+1), so bit 1 is constant 0 automatically.
* **Division**: restoring with pruning, `q_i = (B>>w == 0) & (A>>i >= B)` on only w=n−i bits. B=0 then gives all
  ones, as the spec requires. radix-2^k digits compare against every j·B in parallel: multiples are precomputed once
  from balanced heaps (`pre`) or each candidate is its own heap (`heap`). An optional larger first digit group (`-fK`)
  uses cheap truncated compares. Thermometer → binary digit, one-hot remainder select.
* **isqrt**: digit-by-digit with the remainder bound R ≤ 2Q used for pruning. radix-2^k candidates are bit heaps
  R' − d·Q·2^(k+1) − d², and a large first group works on constants only. The other variant is `thermobal`:
  balanced, memo-shared constant comparators X ≥ k² plus thermometer → binary. That is a semantic table of the k²
  thresholds, not a minterm table.
* **dotfma**: exact integer accumulation in a bit heap. Sign and magnitude come from P+Q, P−Q and Q−P heaps computed
  in parallel and selected, never by conditional negation in series. Zero-sign rules fall out of the select. The
  E4M3 RNE encoder is either a *table derived from the encode function on the small magnitude sub-domain*
  (≤9 inputs; synthesised by ABC collapse/sop/fx or muxes, spliced in; `tab-*`) or structural LZD + shifter + RNE
  increment (`norm`). The `tabsel` variants encode each candidate before the select. In ex250 the E2M1 products are
  either a decode-to-int plus 4×4 PP (`ppp`) or a 6-input product table (`psop`/`pflat`). For ex253 (`sortpop`),
  popcounts of the 8 low and 8 high lane bits come from Batcher sorting networks (parity from an XOR tree), followed
  by a table over (c1,c0) or add+table. ex254 uses a 1/512 fixed-point grid with a one-hot exponent decode of the
  addend, a 20-bit signed pair, a subnormal-aware RNE encoder, saturation at 0x7e and a NaN override.
* **ABC post-pass** (`+dc2`, `+dch`, `+dch2`, `+syn2`, `+drw`, `+dc2b`; see `gen/intarith_polish.py`): run on the raw
  front and registered only when it is not dominated. It mostly trades depth for area on the large benches. On the
  small div/isqrt benches it also cuts depth a lot (ex265 134@20 → 64@11, ex266 → 157@12).

## Results (raw = semantic structure only; score = brief formula over all registered intarith/dotfma points)
| bench | shallowest raw | smallest raw | best +abc (shallowest) | VBS min/max depth pts | score ours | score ABC generic |
|---|---|---|---|---|---|---|
| ex250 | 714@27 `tdm-arr0-tab-flatb-psop` | 528@39 | 652@27 | 887@14 / 215@40 | 18.2 | 3.5 |
| ex251 | 447@24 `tdm-arrc0-tab-flatb-ppp` | 405@29 | 427@24 | 2805@14 / 222@45 | 29.2 | 2.5 |
| ex252 | 163@22 `tdm-arr0-tab-bdd` | 156@23 | 155@19 | 703@14 / 120@29 | 50.7 | 2.2 |
| ex253 | 254@15 `sortpop-tab2-flatb` | 121@21 | 215@15 | 195@12 / 106@23 | 53.2 | 7.5 |
| ex254 | 1156@43 `tdm-arrc0-norm-psop` | 904@58 | 970@42 | 3418@14 / 256@71 | 10.2 | 6.3 |
| ex255 | 98@12 `and-dadda-arr0-area` | 95@13 | 95@12 | 143@8 / 69@13 | 25.0 | 12.5 |
| ex256 | 178@15 `and-dadda-arr0-depth` | 145@19 | 172@15 | 364@11 / 123@20 | 45.0 | 6.2 |
| ex257 | 276@17 `and-dadda-arr0-depth` | 222@23 | 269@17 | 2627@13 / 200@34 | 56.1 | 3.3 |
| ex258 | 388@19 `and-tdm-arr0-depth` | 315@27 | 378@19 | 14291@15 / 289@34 | 67.1 | 1.6 |
| ex259 | 528@20 `and-dadda-arr0-depth` | 424@31 | 483@21 | 49675@17 / 391@34 | 72.6 | 0.3 |
| ex260 | 98@12 `and-dadda-arr0-area` | 95@13 | 95@12 | 74@8 / 65@13 | 14.2 | 16.4 |
| ex261 | 178@15 `and-dadda-arr0-depth` | 145@19 | 172@15 | 1102@10 / 127@27 | 54.6 | 10.0 |
| ex262 | 276@17 `and-tdm-arr0-depth` | 222@23 | 270@17 | 1779@13 / 200@37 | 66.7 | 6.8 |
| ex263 | 391@19 `and-dadda-arr0-depth` | 315@27 | 388@19 | 4352@15 / 284@35 | 70.4 | 2.8 |
| ex264 | 528@20 `and-dadda-arr0-depth` | 424@31 | 483@21 | 15667@17 / 380@65 | 77.8 | 0.9 |
| ex265 | 183@15 `radix8-pre-arrc2` | 183@15 | 64@11 | 48@6 / 37@13 | 9.5 | 16.2 |
| ex266 | 556@19 `radix16-pre-arrc2` | 190@22 | 157@12 | 95@8 / 71@23 | 34.8 | 18.1 |
| ex267 | 801@22 `radix16-pre-arrc2` | 192@42 | 406@15 | 218@10 / 115@43 | 45.6 | 15.1 |
| ex268 | 1207@26 `radix16-pre-arrc2` | 259@59 | 603@20 | 473@12 / 164@61 | 45.4 | 9.7 |
| ex269 | 1870@31 `radix16-pre-arrc2` | 346@70 | 1134@27 | 1361@14 / 225@76 | 56.7 | 8.8 |
| ex270 | 278@15 `sqfold-tdm-arr0-depth` | 196@27 | 259@15 | 305@9 / 130@28 | 34.2 | 26.6 |
| ex271 | 469@17 `sqfold-dadda-arr0-depth` | 324@35 | 442@17 | 1079@11 / 254@46 | 66.3 | 13.7 |
| ex272 | 716@19 `sqfold-dadda-arr0-depth` | 484@43 | 698@19 | 5425@13 / 393@43 | 57.9 | 8.9 |
| ex273 | 965@21 `sqfold-dadda-arr0-depth` | 676@51 | 945@21 | 26652@15 / 590@61 | 64.7 | 2.7 |
| ex274 | 1263@22 `sqfold-dadda-arr0-depth` | 900@59 | 1246@22 | 90575@17 / 807@68 | 74.5 | 1.5 |
| ex275 | 67@9 `radix4-f4-dadda-arr0` | 67@9 | 46@8 | 33@6 / 32@7 | 0.0 | 0.0 |
| ex276 | 160@11 `radix8-f5-dadda-arrc2` | 160@11 | 135@10 | 69@8 / 56@19 | 35.9 | 20.6 |
| ex277 | 446@14 `thermobal` | 225@27 | 298@12 | 148@10 / 93@34 | 47.3 | 24.5 |
| ex278 | 892@15 `thermobal` | 279@45 | 618@14 | 437@12 / 163@45 | 53.9 | 17.1 |
| ex279 | 1761@16 `thermobal` | 367@58 | 1317@15 | 1371@13 / 204@65 | 60.2 | 13.0 |

Mean score over the 30 benches: **46.6** (intarith 49.5, dotfma 32.3). The ABC generic seeds score 9.3. They still
win on ex260, ex265 and ex275 (0 for both on ex275).

## What helped / what did not
* Helped: `arr` adders (−2 to −4 levels on multipliers and squares); radix-2^k division and isqrt with parallel
  candidates (ex269 63 → 31 levels raw); balanced constant comparators (isqrt 16 levels at 16 bits); sorting-network
  popcount (ex253 19 → 15); the ABC post-pass on small div/isqrt.
* Did not help: Booth (deeper); column-by-column three-greedy without HA (it degenerates into a ripple, 25 levels at
  8×8); a mux-tree isqrt (`cmpmux`, removed from the front); ABC `&sopb`/`&if -g`/`&dsdb` depth passes on the
  multipliers (no gain, more area).
* Shallow limit: an FA sum costs 4 AIG levels at equal arrival, so FA trees plus a prefix adder reach 8×8 @20 and
  16-bit square @22 (VBS knees 19:475 and 21:1024), with area +10..20 %.

## Open issues
* Small benches (ex255, ex260, ex265, ex275 with 8 inputs): the VBS (for example 33@6 and 48@6) is far shallower
  than any structured seed. Those points need exact or collapse-style synthesis.
* ex254 (raw 42 levels vs VBS 26:350) and ex250 (27 vs 18:285) are still deep. They need a real FP-add
  organisation: exponent compare, alignment, far/near path, leading-one prediction instead of LZD after the add.
* Division and isqrt shallow points have 1.3–2× the VBS area at equal depth.
