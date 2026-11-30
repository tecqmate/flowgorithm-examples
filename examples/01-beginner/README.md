# Beginner Examples

Foundational Flowgorithm examples for first-time learners.

**Difficulty:** Beginner | **Estimated time:** 1-2 hours | **Prerequisites:** Flowgorithm installed

## Concepts Covered
- Output/Input, variables, assignment
- Basic arithmetic expressions
- If/Else decisions and comparisons
- While loops and counters

## Examples

| # | File | Objective | Key Inputs | Expected Output | Edge Cases | Concepts | Screenshot |
|---|------|-----------|------------|-----------------|------------|----------|------------|
| 01 | `01-hello-world.fprg` | Display a message | None | `Hello, World!` | N/A | Output, flow | ![Hello World flowchart](./01-hello-world.png) |
| 02 | `02-simple-addition.fprg` | Add two numbers | `5, 3` | `Sum = 8` | `0,0`, negatives | Input, variables, assign | ![Simple addition flowchart](./02-simple-addition.png) |
| 03 | `03-area-of-rectangle.fprg` | Calculate rectangle area | `5, 4` | `Area = 20` | decimals, zero | Real, expressions | ![Area of rectangle flowchart](./03-area-of-rectangle.png) |
| 04 | `04-even-or-odd.fprg` | Check even/odd | `7` | `Odd` | `0`, negative | If/Else, `%` | ![Even or odd flowchart](./04-even-or-odd.png) |
| 05 | `05-simple-loop-counter.fprg` | Count 1..N | `5` | `1..5` | `0`, `1` | While, counter | ![Simple loop counter flowchart](./05-simple-loop-counter.png) |
| 06 | `06-temperature-converter.fprg` | Convert Celsius to Fahrenheit | `0` | `Fahrenheit = 32` | negative, decimals | Real, formula | ![Temperature converter flowchart](./06-temperature-converter.png) |
| 07 | `07-simple-interest.fprg` | Calculate simple interest | `1000, 5, 2` | `Interest=100, Total=1100` | zero values | Real, multi-step | ![Simple interest flowchart](./07-simple-interest.png) |
| 08 | `08-largest-of-three.fprg` | Find largest of three | `3, 9, 5` | `Largest = 9` | equal values, negatives | Comparisons | ![Largest of three flowchart](./08-largest-of-three.png) |

## Try It / Edge Cases
- **B01:** Change the message; add a second output line.
- **B02:** Test negative numbers and very large integers.
- **B03:** Try decimal length/width; what should happen if input is negative?
- **B04:** Test `0`, `-2`, `-3`; confirm modulus behavior.
- **B05:** Test `N=0` (should print nothing) and `N=1`.
- **B06:** Test `100C`, `-40C`, decimal values.
- **B07:** Test zero rate/time and decimal inputs.
- **B08:** Test equal numbers and all negatives.

## Exercises
See [Beginner Exercises](../../exercises/01-beginner/README.md) for practice tasks and challenge extensions.

## Related Knowledge Base
- [Flowgorithm Basics](../../knowledge-base/flowgorithm-basics.md)
- [Data Types and Variables](../../knowledge-base/data-types-and-variables.md)
- [Control Flow](../../knowledge-base/control-flow.md)

## Next Level
Move to [Intermediate](../02-intermediate/).