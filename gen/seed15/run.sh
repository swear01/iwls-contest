#!/usr/bin/env bash
# Run from a new directory. The round 14 AIGs, the reference truth tables
# and the official contest archives must be present on this host.
set -eu
G=$(cd "$(dirname "$0")" && pwd)
R=$(cd "$G/../.." && pwd)
J=${JOBS:-4}
git -C "$R" show aa6546e:ladder/FRONTS.tsv > before.tsv
g++ -std=c++17 -O3 "$G/../seed12/resynth.cpp" -o engine
cat > nearby <<'EOF'
#!/bin/sh
exec "$(dirname "$0")/engine" "$@" --bounded --products --recover --xor --explore --neighbors --passes 3
EOF
sed 's/--neighbors/--neighbors --skew/' nearby > skew
chmod +x nearby skew
walk() {
    local mode=$1 out=$2 seed=$3 limit=$4 span=$5
    shift 5
    python3 "$G/../seed14/walk.py" before.tsv --jobs "$J" --engine "$mode" \
        --seed "$seed" --limit "$limit" --span "$span" --out "$out" --bench "$@"
}
first=(ex286 ex288 ex250 ex276 ex277 ex285 ex287 ex289 ex245 ex256)
second=(ex211 ex213 ex240 ex245 ex247 ex248 ex250 ex252 ex254 ex256 ex265 ex266
        ex276 ex277 ex280 ex281 ex282 ex283 ex284 ex285 ex286 ex287 ex288 ex289)
walk nearby passA 157019 700 4 "${first[@]}"
walk skew passB 157019 700 4 "${first[@]}"
for mode in nearby skew; do
    walk "$mode" "$mode-2" 159613 470 3 "${second[@]}"
done
mkdir wing separate
(
    cd wing
    python3 "$G/split.py" "$R"
    python3 "$G/refine.py"
    python3 "$G/tight.py" --engine ../skew --jobs "$J" --out narrow
)
(cd separate && python3 "$G/split.py" "$R" --separate)
python3 "$G/collect.py" inputs
python3 "$R/scripts/seed_batch.py" input.tsv --before before.tsv --out batch --jobs "$J"
python3 "$G/collect.py" compare
python3 "$R/scripts/seed_batch.py" audit.tsv --before before.tsv --out audit --jobs "$J"
python3 "$G/collect.py" check
python3 "$G/../seed14/walk.py" trial.tsv --bench ex240 --limit 1450 --span 6 --jobs "$J" --engine skew --seed 181340 --out follow
python3 "$R/scripts/seed_batch.py" follow/manifest.tsv --before trial.tsv --out follow-check --jobs "$J"
python3 "$G/collect.py" finish
python3 "$R/scripts/score_ladder.py" before.tsv final.tsv
python3 "$R/scripts/score_joined.py" --tsv joined.tsv before.tsv control.tsv skew.tsv paired.tsv trial.tsv final.tsv
