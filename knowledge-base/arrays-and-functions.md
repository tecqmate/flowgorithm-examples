# Arrays and Functions

## Arrays
Arrays store multiple values of the same type.

### 1D Arrays
- Declare with size: `Integer numbers[5]`
- Index starts at `0` in Flowgorithm.
- Last valid index is `size - 1`.

### 2D Arrays
- Declare with rows,cols: `Integer matrix[2,2]`
- Use nested loops: outer for rows, inner for columns.

## Functions
- **Parameters:** inputs to the function.
- **Return type:** value produced or `None`.
- **Call:** pass arguments matching parameter order/types.

## Recursion
A function that calls itself. Must have:
1. **Base case** - stops recursion.
2. **Recursive case** - moves toward base case.

**Caution:** naive recursion can be slow/redundant; good for learning, be careful for large `n`.

## Related Examples
- [Intermediate 03 - Array Min Max](../examples/02-intermediate/03-array-min-max.fprg)
- [Intermediate 08 - Linear Search](../examples/02-intermediate/08-linear-search.fprg)
- [Advanced 01 - Binary Search](../examples/03-advanced/01-binary-search.fprg)
- [Advanced 03 - Recursive Fibonacci](../examples/03-advanced/03-recursive-fibonacci.fprg)
- [Advanced 04 - Matrix Addition](../examples/03-advanced/04-matrix-addition.fprg)
- [Advanced 05 - Stack Push Pop](../examples/03-advanced/05-stack-push-pop.fprg)