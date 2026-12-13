#!/bin/sh
# Fetch the official contest data into data/ (not tracked by git).
#   data/contest/           IWLS 2026 contest repo (truth tables, scorer, frozen VBS), pinned commit
#   data/truth -> contest/benchmarks/truth
#   data/official -> contest
#   data/iwls27.genlib      IWLS 2027 library (BOM and CR stripped so ABC reads it)
set -eu
cd "$(dirname "$0")/.."
mkdir -p data
COMMIT=91ad493f4b7732fcbf5384c24c18baef3e07a0c2
if [ ! -d data/contest ]; then
  git clone --filter=blob:none https://github.com/alanminko/iwls2026-ls-contest data/contest
fi
git -C data/contest checkout -q "$COMMIT"
if [ ! -d data/contest/benchmarks/truth ]; then
  mkdir -p data/contest/benchmarks/truth
  tar -xzf data/contest/benchmarks/iwls2026_truth_tables.tar.gz -C data/contest/benchmarks/truth --strip-components=1
fi
ln -sfn contest/benchmarks/truth data/truth
ln -sfn contest data/official
curl -sSfL https://www.iwls.org/iwls2027/contest/iwls27.genlib | sed '1s/^\xEF\xBB\xBF//; s/\r$//' > data/iwls27.genlib
ls data/truth | wc -l
