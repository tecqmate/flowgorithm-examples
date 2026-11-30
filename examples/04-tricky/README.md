# Tricky Examples

Common Flowgorithm pitfalls and defensive patterns. These are designed to expose mistakes learners actually make.

**Difficulty:** Mixed (Beginner+) | **Estimated time:** 1-2 hours | **Prerequisites:** [Beginner](../01-beginner/)

## Concepts Covered
- Off-by-one boundaries
- Integer division/type conversion
- Infinite loops / termination
- Comparison vs assignment
- Sentinel handling
- Array bounds checking
- Floating-point comparison
- Operator precedence

## Examples

| # | File | Objective | Key Inputs | Expected Output | Pitfall | Concepts | Screenshot |
|---|------|-----------|------------|-----------------|---------|----------|------------|
| 01 | `01-off-by-one-loop.fprg` | Correct 1..N loop | `5` | `1..5` | `<` vs `<=`, start value | Loop bounds | ![Off by one loop flowchart](./01-off-by-one-loop.png) |
| 02 | `02-integer-division-gotcha.fprg` | Integer vs real division | `5,2` | int `2`, real `2.5` | truncation | Types, `ToReal` | ![Integer division gotcha flowchart](./02-integer-division-gotcha.png) |
| 03 | `03-infinite-loop-fix.fprg` | Loop termination | `3` | `3,2,1,0` | missing update | While control | ![Infinite loop fix flowchart](./03-infinite-loop-fix.png) |
| 04 | `04-assignment-vs-comparison.fprg` | Correct comparison | `7` | correct message | `=` vs `==` | Conditions | ![Assignment vs comparison flowchart](./04-assignment-vs-comparison.png) |
| 05 | `05-sentinel-value-handling.fprg` | Sentinel not processed | `5,3,-1` | count/sum/avg | processing sentinel | Sentinel loop | ![Sentinel handling flowchart](./05-sentinel-value-handling.png) |
| 06 | `06-array-index-out-of-bounds.fprg` | Guard array index | `2`, then `5` | value / bounds error | invalid index | Arrays, validation | ![Array index out of bounds flowchart](./06-array-index-out-of-bounds.png) |
| 07 | `07-floating-point-comparison.fprg` | Real comparison | built-in | direct vs epsilon | float equality | Real precision | ![Floating point comparison flowchart](./07-floating-point-comparison.png) |
| 08 | `08-operator-precedence.fprg` | Precedence clarity | built-in | shows precedence | missing parens | Expressions | ![Operator precedence flowchart](./08-operator-precedence.png) |

## Try It / Edge Cases
- Intentionally break each example (remove update, change bound, remove `ToReal`, skip bounds check) and observe.
- Add your own pitfall case when learners report confusion.

## Exercises
See [Tricky Exercises](../../exercises/04-tricky/README.md).

## Related Knowledge Base
- [Common Errors and Debugging](../../knowledge-base/common-errors-and-debugging.md)
- [Data Types and Variables](../../knowledge-base/data-types-and-variables.md)
- [Control Flow](../../knowledge-base/control-flow.md)
- [Arrays and Functions](../../knowledge-base/arrays-and-functions.md)