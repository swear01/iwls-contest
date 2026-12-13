# fpunary AND breakdown by block (raw seeds, no +post)

Tool: `gen/fpunary_breakdown.py bench:variant ...` rebuilds the variant with the generator (ABC
table cache), tags each AND with the block that created it (structural hashing: first creator
wins; no cross-block sharing was observed to matter, all blocks sum exactly to the file's AND
count), keeps only the output cone, then cuts every block out as a standalone AIG (fanins from
other blocks -> PIs) and counts it with ABC `strash; print_stats`.  Standalone counts equal the
tagged counts in every case (blocks are disjoint).  Raw output: `seeds/fpunary/tmp/breakdown.tsv`.

Blocks: front = z=(m!=0) OR tree + residue table r(e) (ex239 only); core = ABC table, or
bipartite T1+T2+corr + carry-save/prefix adder (add3), or squarer (pp / Dadda+prefix / RNE
round+normalise); Fe = special-value/exponent table (incl. NaN/inf/0 classes); final = selC/selI
AND-OR mux to the 16 outputs (+ odd-sign XOR).  No exception patches in any of these seeds.
Format: ANDs@block-local depth.

| bench | pick | variant | total@lev | front | core | Fe | final |
|---|---|---|---|---|---|---|---|
| ex220 exp fp16 | small | win/mux-sop | 12566@26 | 4@3 | tab 12504@24 | 28@6 | 30@2 |
| ex220 | shallow | win/sop-sop | 25239@23 | 5@4 | tab 25177@21 | 27@6 | 30@2 |
| ex226 sin fp16 | small | win/mux-sop | 38044@28 | 0 | tab 37974@24 | 14@4 | 56@5 |
| ex226 | shallow | win/sop-sop | 57705@23 | 0 | tab 57637@21 | 12@4 | 56@5 |
| ex230 sigm fp16 | small | win/mux-sop | 7666@27 | 4@3 | tab 7601@25 | 33@7 | 28@2 |
| ex230 | shallow | win/sop-sop | 17000@22 | 6@4 | tab 16935@20 | 31@7 | 28@2 |
| ex231 1/x fp16 | small | pow/bip34-sop-ser | 997@29 | 6@4 | T1 377@9 T2 83@8 corr 308@12 add 171@14 | 41@6 | 11@2 |
| ex231 | shallow | pow/deep-deep-ser | 1579@14 | 4@3 | tab 1533@13 | 31@10 | 11@2 |
| ex232 x^2 fp16 | small | pow/arith-sop-ser | 784@61 | 6@4 | pp 45@1 mult 536@46 round 149@14 | 37@6 | 11@2 |
| ex232 | shallow | pow/deep-deep-ser | 2011@14 | 5@4 | tab 1966@13 | 29@7 | 11@2 |
| ex235 1/sqrt fp16 | small | pow/bip34-sop-ser | 1367@31 | 4@4 | T1 381@10 T2 151@10 corr 603@15 add 171@14 | 46@8 | 11@2 |
| ex235 | shallow | pow/deep-sop-ser | 2612@15 | 3@3 | tab 2552@14 | 46@8 | 11@2 |
| ex239 1/cbrt fp16 | small | pow/bip44-sop-ser | 1873@39 | z 4@3 r 22@7 | T1 552@10 T2 186@11 corr 858@15 add 171@14 | 69@8 | 11@2 |
| ex239 | shallow | pow/deep-sop-ser | 3255@22 | z 7@4 r 22@7 | tab 3146@14 | 69@8 | 11@2 |
| ex206 sin bf16 | both | win/sop-sop | 38786@24 | 0 | tab 38711@20 | 19@7 | 56@5 |
| ex211 x^2 bf16 | small | pow/deep-deep-ser | 251@31 | 5@3 | tab 191@23 | 47@14 | 8@2 |
| ex211 | shallow | pow/sopr-sopr-ser | 327@11 | 4@3 | tab 254@9 | 61@8 | 8@2 |

## Window core table alone (ex220 / ex226), 15 inputs (m[10] + e_low[b]), 15 live outputs

| bench | core script | plain | +syn (POST["syn"]) |
|---|---|---|---|
| ex220 | sop | 25177@21 | 25475@17 |
| ex220 | mux | 12504@24 | 12240@23 |
| ex226 | sop | 57637@21 | 58344@17 |
| ex226 | mux | 37974@24 | 37926@23 |

Whole-circuit +syn (registered): ex220 sop 25497@19, mux 12238@24; ex226 sop 58364@19, mux 38148@25.

## Where the area goes
- Window benches: the core table is 99.2-99.9% of the ANDs; front/Fe/final total 60-90 ANDs.
  +syn cuts the core only in depth (-4 lev), not in area (within ±2%).
- Power benches: the core is 76-98% (bf16 ex211: 76-78%, Fe 47-61). In bipartite cores corr is the largest part (33-49% of core),
  then T1; the adder is a fixed 171@14. Fe is 30-70 ANDs and final is 11.
- Depth: bipartite and squarer stack table depth + add3 (14) and pay ~2x the depth of the flat
  table for ~0.5x the area. The squarer's Dadda+prefix stage (46 lev) dominates ex232-small.
