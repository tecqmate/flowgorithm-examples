# Advanced Examples

Problem-solving examples using search, sort, recursion, 2D arrays, and stack simulation.

**Difficulty:** Advanced | **Estimated time:** 3-6 hours | **Prerequisites:** [Intermediate](../02-intermediate/)

## Concepts Covered
- Binary search (divide and conquer)
- Bubble sort (nested loops, swaps)
- Recursion and base cases
- 2D array traversal
- Stack LIFO and overflow/underflow

## Examples

| # | File | Objective | Key Inputs | Expected Output | Edge Cases | Concepts | Screenshot |
|---|------|-----------|------------|-----------------|------------|----------|------------|
| 01 | `01-binary-search.fprg` | Search sorted array | `23` | `Found at index: 5` | missing value, first/last | Binary search | ![Binary search flowchart](./01-binary-search.png) |
| 02 | `02-bubble-sort.fprg` | Sort 5 ints | `5,1,4,2,8` | `1,2,4,5,8` | sorted, reverse | Nested loops, swap | ![Bubble sort flowchart](./02-bubble-sort.png) |
| 03 | `03-recursive-fibonacci.fprg` | Fibonacci(n) | `7` | `13` | `0,1`, negative, large n | Recursion | ![Recursive fibonacci flowchart](./03-recursive-fibonacci.png) |
| 04 | `04-matrix-addition.fprg` | Add 2x2 matrices | A=`1,2,3,4`, B=`5,6,7,8` | `6 8 / 10 12` | zeros, negatives | 2D arrays | ![Matrix addition flowchart](./04-matrix-addition.png) |
| 05 | `05-stack-push-pop.fprg` | Stack operations | push 10,20; pop; display; exit | pushed/popped/displayed | overflow, underflow, invalid | Stack, LIFO | ![Stack push pop flowchart](./05-stack-push-pop.png) |

## Try It / Edge Cases
- **A01:** Search for missing value; first element `2`; last `38`.
- **A02:** Already sorted input; reverse sorted; duplicates.
- **A03:** `n=0,1`; avoid very large n (slow recursion).
- **A04:** Zeros and negatives; verify row/column indexing.
- **A05:** Pop when empty, push until full, invalid menu choice.

## Exercises
See [Advanced Exercises](../../exercises/03-advanced/README.md).

## Related Knowledge Base
- [Arrays and Functions](../../knowledge-base/arrays-and-functions.md)
- [Pseudocode to Flowchart Mapping](../../knowledge-base/pseudocode-to-flowchart-mapping.md)
- [Common Errors and Debugging](../../knowledge-base/common-errors-and-debugging.md)

## Next Level
Check [Tricky](../04-tricky/) for common pitfalls.