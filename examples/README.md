# Flowgorithm Examples

This directory contains Flowgorithm (`.fprg`) examples organized by difficulty. Each example should have a matching `.png` screenshot and is documented in its level README.

## Levels

| Level | Folder | Focus | Prerequisites | Examples |
|-------|--------|-------|---------------|----------|
| Beginner | [`01-beginner/`](./01-beginner/) | I/O, variables, decisions, loops, basic math | None | 8 |
| Intermediate | [`02-intermediate/`](./02-intermediate/) | Accumulators, arrays, menus, strings, search/prime/series | Beginner | 8 |
| Advanced | [`03-advanced/`](./03-advanced/) | Search, sort, recursion, 2D arrays, stack | Intermediate | 5 |
| Tricky | [`04-tricky/`](./04-tricky/) | Pitfalls and defensive patterns | Beginner+ | 8 |

## How to Use

1. Open a `.fprg` in Flowgorithm.
2. Read the level README for objective, sample I/O, edge cases, and screenshot.
3. Run step-by-step and watch variables.
4. Try edge cases from [tests/runtime-test-matrix.md](../tests/runtime-test-matrix.md).
5. Do the matching exercises in [`../exercises/`](../exercises/).

## Documentation Schema (per level README)

| Column | Meaning |
|--------|---------|
| File | `.fprg` filename |
| Objective | What it teaches |
| Key Inputs | Sample input |
| Expected Output | Expected behavior/output |
| Edge Cases | What to test |
| Concepts | Related concepts |
| Screenshot | Chart visual |