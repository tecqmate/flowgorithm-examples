# Common Errors and Debugging

## Frequent Mistakes

| Symptom | Likely Cause | Fix | Example |
|---------|--------------|-----|---------|
| Loop runs one too many/few times | Off-by-one bound/start | Check start, `<` vs `<=`, last iteration | [Tricky 01](../examples/04-tricky/01-off-by-one-loop.fprg) |
| Decimal lost in division | Integer division | `ToReal()` or Real variables | [Tricky 02](../examples/04-tricky/02-integer-division-gotcha.fprg) |
| Program never ends | Loop variable not updated / bad condition | Ensure progress toward termination | [Tricky 03](../examples/04-tricky/03-infinite-loop-fix.fprg) |
| Wrong branch taken | Comparison logic error | Use `==` in conditions; trace truth table | [Tricky 04](../examples/04-tricky/04-assignment-vs-comparison.fprg) |
| Sentinel included in result | Processed before checking | Read-check-process-read | [Tricky 05](../examples/04-tricky/05-sentinel-value-handling.fprg) |
| Array index out of range | Index outside `0..size-1` | Guard bounds before access | [Tricky 06](../examples/04-tricky/06-array-index-out-of-bounds.fprg) |
| Float equality unexpected | Real precision/representation | Compare with epsilon | [Tricky 07](../examples/04-tricky/07-floating-point-comparison.fprg) |
| Wrong calculation order | Operator precedence assumption | Add parentheses | [Tricky 08](../examples/04-tricky/08-operator-precedence.fprg) |

## Debugging Workflow in Flowgorithm
1. **Reproduce** - smallest failing input.
2. **Step-run** - execute shape by shape.
3. **Watch variables** - check after every assignment/loop.
4. **Boundary test** - first, last, empty, invalid, max.
5. **Isolate** - disable/simplify sections.
6. **Fix & retest** - use [runtime test matrix](../tests/runtime-test-matrix.md).

## Pre-Submit Checklist
- [ ] Types declared correctly
- [ ] Accumulators/counters initialized
- [ ] Loop termination guaranteed
- [ ] Array indices guarded
- [ ] Division by zero handled
- [ ] Edge cases tested and documented