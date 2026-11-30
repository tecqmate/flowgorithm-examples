# Data Types and Variables

## Common Data Types

| Type | Use for | Example values | Notes |
|------|---------|----------------|-------|
| `Integer` | Whole numbers | `0`, `-5`, `42` | Integer division truncates |
| `Real` | Decimal numbers | `3.14`, `-0.5` | Use for averages/measurements |
| `String` | Text | `"Hello"` | Concatenate with `&` |
| `Boolean` | True/false | `true`, `false` | Result of comparisons |

## Variables
- **Declaration:** creates name and type before use.
- **Assignment:** updates value with `=` in assignment statements.
- **Initialization:** set a starting value (especially accumulators/counters).

## Naming Guidelines
- Use descriptive camelCase: `studentCount`, `totalPrice`.
- Avoid ambiguous names: `data`, `temp2` (unless truly temporary).
- Use singular/plural appropriately: `number`, `numbers[]`.

## Type Pitfalls
- **Integer division:** `5 / 2` in integer context gives `2`. Use `ToReal(...)` when needed. See [Tricky 02](../examples/04-tricky/02-integer-division-gotcha.fprg).
- **Float comparison:** direct equality on Real can be risky; use epsilon. See [Tricky 07](../examples/04-tricky/07-floating-point-comparison.fprg).
- **String vs number:** input type should match expected use.

## Related Examples
- [Beginner 03 - Area of Rectangle](../examples/01-beginner/03-area-of-rectangle.fprg)
- [Beginner 07 - Simple Interest](../examples/01-beginner/07-simple-interest.fprg)
- [Tricky 02 - Integer Division Gotcha](../examples/04-tricky/02-integer-division-gotcha.fprg)