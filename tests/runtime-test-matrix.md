# Runtime Test Matrix

Manual/GUI runtime verification checklist for Flowgorithm examples.  
**Environment:** Flowgorithm for Windows (tested with local install at `C:\Users\admin\Documents\Flowgorithm\Flowgorithm.exe`).  
**Status legend:** `Not run` / `Pass` / `Fail` / `Blocked`.

> Screenshots confirm charts load/render. Runtime pass requires executing in Flowgorithm with listed inputs and confirming expected output.

| ID | File | Inputs | Expected Output | Edge Cases | Status | Notes |
|----|------|--------|-----------------|------------|--------|-------|
| B01 | `examples/01-beginner/01-hello-world.fprg` | None | `Hello, World!` | N/A | Not run |  |
| B02 | `examples/01-beginner/02-simple-addition.fprg` | `5`, `3` | `Sum = 8` | `0,0`; `-2,5`; large ints | Not run |  |
| B03 | `examples/01-beginner/03-area-of-rectangle.fprg` | `5`, `4` | `Area = 20` | decimals `2.5,4`; `0,5` | Not run |  |
| B04 | `examples/01-beginner/04-even-or-odd.fprg` | `7` | `Odd` | `0` even; `-2` even; `-3` odd | Not run |  |
| B05 | `examples/01-beginner/05-simple-loop-counter.fprg` | `5` | `1..5` each line | `0` (no numbers); `1` | Not run |  |
| I01 | `examples/02-intermediate/01-sum-of-n-numbers.fprg` | `5` | `Sum = 15` | `0` -> 0; `1` -> 1 | Not run |  |
| I02 | `examples/02-intermediate/02-factorial.fprg` | `5` | `Factorial = 120` | `0` -> 1; `1` -> 1; `-1` error msg | Not run |  |
| I03 | `examples/02-intermediate/03-array-min-max.fprg` | `3,1,4,1,5` | `Min = 1`, `Max = 5` | all same; negatives | Not run |  |
| I04 | `examples/02-intermediate/04-menu-driven-calculator.fprg` | `1,10,5` | `Result = 15` | div by 0 choice 4; invalid choice 9 | Not run |  |
| I05 | `examples/02-intermediate/05-string-reversal.fprg` | `hello` | `Reversed = olleh` | empty string; palindrome | Not run |  |
| A01 | `examples/03-advanced/01-binary-search.fprg` | `23` | `Found at index: 5` | missing `10`; first/last element | Not run | Array is pre-sorted |
| A02 | `examples/03-advanced/02-bubble-sort.fprg` | `5,1,4,2,8` | `1,2,4,5,8` | already sorted; reverse | Not run |  |
| A03 | `examples/03-advanced/03-recursive-fibonacci.fprg` | `7` | `Fibonacci(7) = 13` | `0`->0; `1`->1; negative rejected | Not run | Recursive; large n slow |
| A04 | `examples/03-advanced/04-matrix-addition.fprg` | A=`1,2,3,4` B=`5,6,7,8` | `6 8` / `10 12` | zeros; negatives | Not run | 2x2 fixed |
| A05 | `examples/03-advanced/05-stack-push-pop.fprg` | Push 10, Push 20, Pop, Display, Exit | `Pushed:10`, `Pushed:20`, `Popped:20`, `Stack (top to bottom): 10`, exit | pop empty; push full; invalid choice | Not run | Menu-driven |
| T01 | `examples/04-tricky/01-off-by-one-loop.fprg` | `5` | `1..5` and note | `0`; `1` | Not run |  |
| T02 | `examples/04-tricky/02-integer-division-gotcha.fprg` | `5,2` | integer `2`, real `2.5`, lesson | `b=0`; `4,2` | Not run | Depends on Flowgorithm type behavior |
| T03 | `examples/04-tricky/03-infinite-loop-fix.fprg` | `3` | `n = 3,2,1,0`, ended msg | `0`; `-1` (no loop body) | Not run |  |
| T04 | `examples/04-tricky/04-assignment-vs-comparison.fprg` | `7` | Correct comparison message | `8` -> not 7 | Not run |  |
| T05 | `examples/04-tricky/05-sentinel-value-handling.fprg` | `5,3,-1` | `Count=2, Sum=8, Average=4` | only `-1`; one value | Not run |  |
| T06 | `examples/04-tricky/06-array-index-out-of-bounds.fprg` | see example | out-of-bounds guarded | invalid index | Not run | New |
| T07 | `examples/04-tricky/07-floating-point-comparison.fprg` | see example | demonstrates epsilon/comparison issue | near-equal values | Not run | New |
| T08 | `examples/04-tricky/08-operator-precedence.fprg` | see example | shows precedence/pitfall | same values with/without parens | Not run | New |