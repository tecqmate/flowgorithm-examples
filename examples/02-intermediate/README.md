# Intermediate Examples

Logic-building examples with accumulation, arrays, menus, strings, and basic algorithms.

**Difficulty:** Intermediate | **Estimated time:** 2-4 hours | **Prerequisites:** [Beginner](../01-beginner/)

## Concepts Covered
- Accumulator pattern
- Loop bounds and validation
- Arrays, traversal, search
- Menu/branching logic
- String length/indexing/concatenation
- Prime check and iterative series

## Examples

| # | File | Objective | Key Inputs | Expected Output | Edge Cases | Concepts | Screenshot |
|---|------|-----------|------------|-----------------|------------|----------|------------|
| 01 | `01-sum-of-n-numbers.fprg` | Sum 1..N | `5` | `Sum = 15` | `0`, `1` | Accumulator, while | ![Sum of N numbers flowchart](./01-sum-of-n-numbers.png) |
| 02 | `02-factorial.fprg` | Factorial of N | `5` | `Factorial = 120` | `0`=1, `-1` error | Multiply accumulator | ![Factorial flowchart](./02-factorial.png) |
| 03 | `03-array-min-max.fprg` | Min/max in 5 values | `3,1,4,1,5` | `Min=1, Max=5` | all same, negatives | Arrays, traversal | ![Array min max flowchart](./03-array-min-max.png) |
| 04 | `04-menu-driven-calculator.fprg` | Menu calculator | `1,10,5` | `Result = 15` | divide by 0, invalid choice | If chains, validation | ![Menu calculator flowchart](./04-menu-driven-calculator.png) |
| 05 | `05-string-reversal.fprg` | Reverse string | `hello` | `olleh` | empty, palindrome | `Len`, `Char`, `&` | ![String reversal flowchart](./05-string-reversal.png) |
| 06 | `06-fibonacci-series.fprg` | Print N Fibonacci terms | `7` | `0,1,1,2,3,5,8` | `0`, `1` | Iteration, sequence | ![Fibonacci series flowchart](./06-fibonacci-series.png) |
| 07 | `07-prime-number-check.fprg` | Check if prime | `13` | `13 is prime` | `1`, `2`, negative | Loop, boolean flag | ![Prime check flowchart](./07-prime-number-check.png) |
| 08 | `08-linear-search.fprg` | Find value in array | array `4,7,2,9,1`, target `9` | `Found at index: 3` | not found, first/last | Array search | ![Linear search flowchart](./08-linear-search.png) |

## Try It / Edge Cases
- **I01:** `N=0` should return 0; confirm loop doesn't run.
- **I02:** `0!` is 1; reject negative input.
- **I03:** Try all identical values; try negatives.
- **I04:** Test division by zero and invalid menu choice.
- **I05:** Test empty string and `"aba"`.
- **I06:** Test `N=1`, `N=2`, and invalid `N<=0`.
- **I07:** Test `1`, `2`, `9`, `-5`.
- **I08:** Test missing target and target at index 0/4.

## Exercises
See [Intermediate Exercises](../../exercises/02-intermediate/README.md).

## Related Knowledge Base
- [Control Flow](../../knowledge-base/control-flow.md)
- [Arrays and Functions](../../knowledge-base/arrays-and-functions.md)
- [Common Errors and Debugging](../../knowledge-base/common-errors-and-debugging.md)

## Next Level
Move to [Advanced](../03-advanced/).