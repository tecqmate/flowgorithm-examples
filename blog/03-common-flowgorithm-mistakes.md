# Common Flowgorithm Mistakes (and How to Fix Them)

**Status:** Draft  
**Audience:** Beginners, instructors, self-learners  
**Suggested tags:** flowgorithm, debugging, beginners, programming-mistakes

## Why Mistakes Are Useful
Logic bugs are normal. The goal isn't to avoid every mistake - it's to recognize patterns quickly. Our [Tricky examples](../examples/04-tricky/) focus on the ones we see most often.

## 1. Off-by-One Loop Errors
**Symptom:** missing last value, or one extra iteration.  
**Cause:** wrong start, wrong condition (`<` vs `<=`), or wrong update.  
**Fix:** trace first and last iteration deliberately.  
**Example:** [01-off-by-one-loop.fprg](../examples/04-tricky/01-off-by-one-loop.fprg)

## 2. Integer Division Gotcha
**Symptom:** `5 / 2` becomes `2`, averages look wrong.  
**Cause:** integer types truncate fractional part.  
**Fix:** use `ToReal()` or Real variables where decimals matter.  
**Example:** [02-integer-division-gotcha.fprg](../examples/04-tricky/02-integer-division-gotcha.fprg)

## 3. Infinite Loops
**Symptom:** program never finishes.  
**Cause:** loop control variable never changes, or condition never becomes false.  
**Fix:** ensure every loop makes progress toward termination.  
**Example:** [03-infinite-loop-fix.fprg](../examples/04-tricky/03-infinite-loop-fix.fprg)

## 4. Assignment vs Comparison Confusion
**Symptom:** condition behaves unexpectedly or logic feels inverted.  
**Cause:** mixing up assignment (`=`) and comparison (`==`).  
**Fix:** in conditions, ask "am I comparing?" - use `==`.  
**Example:** [04-assignment-vs-comparison.fprg](../examples/04-tricky/04-assignment-vs-comparison.fprg)

## 5. Sentinel Value Processed as Data
**Symptom:** count/sum/average includes the stop value (e.g., -1).  
**Cause:** sentinel added before checking.  
**Fix:** use read-check-process-read pattern.  
**Example:** [05-sentinel-value-handling.fprg](../examples/04-tricky/05-sentinel-value-handling.fprg)

## A Debugging Habit That Scales
1. Reproduce with a small input.
2. Step through execution.
3. Watch variables after each shape.
4. Check boundaries and edge cases.
5. Fix, then retest.

More detail: [Common Errors and Debugging](../knowledge-base/common-errors-and-debugging.md).

## Closing
Every bug you debug in Flowgorithm builds intuition you'll use in real programming languages. The chart makes the mistake visible - and that makes the lesson stick.

*Related: [Tricky Examples](../examples/04-tricky/) | [Debugging Knowledge Base](../knowledge-base/common-errors-and-debugging.md)*