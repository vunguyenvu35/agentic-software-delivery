#!/usr/bin/env python3
"""
Token-impact simulator for the process changes made in this round
(scoped testing, prompt-cache ordering, provisional budgets, SRS/SAD
length caps -- see book/content_en.md sections 4.7, 4.8, 4.11, 5.3).

THIS IS A REASONED ESTIMATE, NOT A NEW EMPIRICAL RUN.
It has the same status as the "fast lane" proposal in section 4.11:
drawn from Appendix H's one real experiment plus explicit assumptions
about where tokens go, not a second validated measurement. Replace the
ASSUMPTION constants below with your own numbers (backlog "Tokens"
column, section 4.11 "Measure and set budgets") as soon as you have
~10 real items per level, and re-run.

Usage:
    python3 token_simulation.py
    python3 token_simulation.py --items 40,15,5   # level0,level1,level2 counts
"""

import argparse
import sys

# ---------------------------------------------------------------------------
# ASSUMPTION 1 -- per-level baseline, before this round's changes.
#
# Appendix H measured one bundled run (1 level-2 request + 1 level-1 request
# + 1 level-0 request, done together by the full team) at 1,737k tokens
# total. It does not report a per-level split. The weights below allocate
# that single number across levels in rough proportion to document load
# (level 2 carries SRS+SAD+ADR+full doc set; level 0 carries almost none).
# They are a starting point, not a measurement -- tune them once you have
# real per-level data.
TOTAL_BUNDLED_TOKENS_H = 1_737_000  # Appendix H, group A, thousands->tokens
LEVEL_WEIGHT = {0: 0.08, 1: 0.20, 2: 0.72}  # must sum to 1.0

BASELINE_PER_ITEM = {
    lvl: TOTAL_BUNDLED_TOKENS_H * w for lvl, w in LEVEL_WEIGHT.items()
}

# ---------------------------------------------------------------------------
# ASSUMPTION 2 -- where each rule's savings come from, and how big.
#
# Each entry is: (share of an item's tokens that the rule's target activity
# represents) x (how much of that share the rule removes). The product is
# the fraction of TOTAL item tokens saved. Levels not listed get 0 for that
# rule (e.g. the doc-length cap only applies to level-2 documents).

RULES = {
    # 4.7 / 4.8 / 4.11 rule #9: run only tests covering the changed scope;
    # full suite only at the Tester-PASS and merge gates, not every iteration.
    "scoped_tests": {
        "share_of_tokens": {0: 0.20, 1: 0.20, 2: 0.10},
        "fraction_removed": 0.70,
    },
    # 4.11 rule #10: fixed prompt order (process.md, context.md, task files)
    # so the stable prefix hits the model's prompt cache on every later call.
    "prompt_cache_order": {
        "share_of_tokens": {0: 0.15, 1: 0.15, 2: 0.15},
        "fraction_removed": 0.90,
    },
    # 5.3: cap SRS/SAD length by level; smaller input re-read by every
    # downstream agent in the chain. Level 0/1 barely have such documents.
    "doc_length_cap": {
        "share_of_tokens": {2: 0.20},
        "fraction_removed": 0.25,
    },
}


def per_level_reduction(level: int) -> float:
    total = 0.0
    for rule in RULES.values():
        share = rule["share_of_tokens"].get(level, 0.0)
        total += share * rule["fraction_removed"]
    return total  # fraction of an item's tokens saved at this level


def simulate(counts: dict[int, int]) -> None:
    print("Assumptions: per-level baseline derived from Appendix H's single")
    print("bundled run (1,737k tokens), split 8/20/72% across levels 0/1/2.")
    print("Treat every number below as an estimate to replace with real data.\n")

    print(f"{'Level':<6}{'Items':<7}{'Baseline/item':<16}{'After/item':<14}{'Reduction':<11}")
    grand_before = grand_after = 0
    for lvl in sorted(counts):
        n = counts[lvl]
        base = BASELINE_PER_ITEM[lvl]
        red = per_level_reduction(lvl)
        after = base * (1 - red)
        before_total = base * n
        after_total = after * n
        grand_before += before_total
        grand_after += after_total
        print(f"{lvl:<6}{n:<7}{base/1000:>9.0f}k{'':<5}{after/1000:>8.0f}k{'':<4}{red*100:>6.1f}%")

    print("-" * 54)
    saved = grand_before - grand_after
    print(f"Total items: {sum(counts.values())}")
    print(f"Before: {grand_before/1000:,.0f}k tokens")
    print(f"After:  {grand_after/1000:,.0f}k tokens")
    print(f"Saved:  {saved/1000:,.0f}k tokens ({saved/grand_before*100:.1f}%)")
    print()
    print("Not modeled here (directional only, see section 4.11):")
    print("- The provisional-budget check mainly caps the WORST items (a")
    print("  runaway fix round), not the median -- it lowers variance, which")
    print("  this mean-based model cannot show. Expect fewer outliers above")
    print("  ~2x budget than the raw percentage above implies.")
    print("- Savings are not independent in reality (e.g. a scoped test run")
    print("  also produces a shorter report to cache). Treat the total as an")
    print("  upper-ish bound until measured.")


def parse_counts(arg: str) -> dict[int, int]:
    parts = [int(x) for x in arg.split(",")]
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("expected 3 comma-separated counts: level0,level1,level2")
    return {0: parts[0], 1: parts[1], 2: parts[2]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--items",
        type=parse_counts,
        default={0: 20, 1: 8, 2: 3},
        help="counts as level0,level1,level2 (default: 20,8,3 -- a small project's quarter)",
    )
    args = ap.parse_args()
    simulate(args.items)
