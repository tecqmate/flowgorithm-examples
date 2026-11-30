# Runtime Test Matrix

Manual/GUI runtime verification checklist for Flowgorithm examples.  
**Environment:** Flowgorithm for Windows (tested with local install at `C:\Users\admin\Documents\Flowgorithm\Flowgorithm.exe`).  
**Status legend:** `Not run` / `Pass` / `Fail` / `Blocked`.

> Screenshots confirm charts load/render. Runtime pass requires executing in Flowgorithm with listed inputs and confirming expected output.

| ID | File | Inputs | Expected Output | Edge Cases | Status | Notes |
|----|------|--------|-----------------|------------|--------|-------|
| B01 | `examples/01-beginner/01-hello-world.fprg` | None | `Hello, World!` | N/A | Not run |  |
| B02 | `examples/01-beginner/02-simple-addition.fprg` | `5`, `3` | `Sum = 8` | `0,0`; `-2,5` | Not run |  |
| B03 | `examples/01-beginner/03-area-of-rectangle.fprg` | `5`, `4` | `Area = 20` | decimals `2.5,4`; `0,5` | Not run |  |
| B04 | `examples/01-beginner/04-even-or-odd.fprg` | `7` | `Odd` | `0` even; `-2` even | Not run |  |
| B05 | `examples/01-beginner/05-simple-loop-counter.fprg` | `5` | `1..5` each line | `0`; `1` | Not run |  |
| B06 | `examples/01-beginner/06-temperature-converter.fprg` | `0` | `Fahrenheit = 32` | `100`; `-40` | Not run |  |
| B07 | `examples/01-beginner/07-simple-interest.fprg` | `1000, 5, 2` | `Simple Interest = 100`, `Total Amount = 1100` | zero rate/time | Not run |  |
| B08 | `examples/01-beginner/08-largest-of-three.fprg` | `3,9,5` | `Largest = 9` | equal values; negatives | Not run |  |
| I01 | `examples/02-intermediate/01-sum-of-n-numbers.fprg` | `5` | `Sum = 15` | `0` -> 0; `1` -> 1 | Not run |  |
| I02 | `examples/02-intermediate/02-factorial.fprg` | `5` | `Factorial = 120` | `0` -> 1; `-1` error | Not run |  |
| I03 | `examples/02-intermediate/03-array-min-max.fprg` | `3,1,4,1,5` | `Min = 1`, `Max = 5` | all same; negatives | Not run |  |
| I04 | `examples/02-intermediate/04-menu-driven-calculator.fprg` | `1,10,5` | `Result = 15` | div by 0; invalid choice | Not run |  |
| I05 | `examples/02-intermediate/05-string-reversal.fprg` | `hello` | `Reversed = olleh` | empty; palindrome | Not run |  |
| I06 | `examples/02-intermediate/06-fibonacci-series.fprg` | `7` | `0,1,1,2,3,5,8` | `1`; `0` invalid | Not run |  |
| I07 | `examples/02-intermediate/07-prime-number-check.fprg` | `13` | `13 is prime` | `1` not prime; `2` prime | Not run |  |
| I08 | `examples/02-intermediate/08-linear-search.fprg` | `4,7,2,9,1`, target `9` | `Found at index: 3` | missing; index 0 | Not run |  |
| A01 | `examples/03-advanced/01-binary-search.fprg` | `23` | `Found at index: 5` | missing `10`; first/last | Not run | Pre-sorted array |
| A02 | `examples/03-advanced/02-bubble-sort.fprg` | `5,1,4,2,8` | `1,2,4,5,8` | already sorted; reverse | Not run |  |
| A03 | `examples/03-advanced/03-recursive-fibonacci.fprg` | `7` | `Fibonacci(7) = 13` | `0`,`1`; negative rejected | Not run | Recursive |
| A04 | `examples/03-advanced/04-matrix-addition.fprg` | A=`1,2,3,4` B=`5,6,7,8` | `6 8` / `10 12` | zeros; negatives | Not run | 2x2 |
| A05 | `examples/03-advanced/05-stack-push-pop.fprg` | Push 10, Push 20, Pop, Display, Exit | pushed/popped/display/exit | underflow; overflow; invalid | Not run | Menu-driven |
| T01 | `examples/04-tricky/01-off-by-one-loop.fprg` | `5` | `1..5` and note | `0`; `1` | Not run |  |
| T02 | `examples/04-tricky/02-integer-division-gotcha.fprg` | `5,2` | integer `2`, real `2.5` | `b=0` | Not run |  |
| T03 | `examples/04-tricky/03-infinite-loop-fix.fprg` | `3` | `n = 3,2,1,0`, ended | `0`; `-1` | Not run |  |
| T04 | `examples/04-tricky/04-assignment-vs-comparison.fprg` | `7` | Correct comparison message | `8` not 7 | Not run |  |
| T05 | `examples/04-tricky/05-sentinel-value-handling.fprg` | `5,3,-1` | `Count=2, Sum=8, Average=4` | only `-1` | Not run |  |
| T06 | `examples/04-tricky/06-array-index-out-of-bounds.fprg` | `2` then `5` | value / out-of-bounds error | `-1` | Not run |  |
| T07 | `examples/04-tricky/07-floating-point-comparison.fprg` | None | direct not equal, epsilon equal | N/A | Not run |  |
| T08 | `examples/04-tricky/08-operator-precedence.fprg` | None | `14`, `20`, `true` | N/A | Not run |  |