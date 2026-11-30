# Control Flow

Control flow determines the order in which statements execute.

## Decisions (If / Else)
Use when behavior depends on a condition.

```text
If number % 2 == 0 Then
    Output "Even"
Else
    Output "Odd"
End If
```

**Tips**
- Conditions use comparison operators: `==`, `!=`, `<`, `>`, `<=`, `>=`.
- Keep branches small; nest only when necessary.

## Loops

| Loop style | Use when | Key risk |
|------------|----------|----------|
| While | Repeat while condition is true | Infinite loop if not updated |
| Counter loop | Known count | Off-by-one bounds |
| Sentinel-controlled | Unknown count, stop on value | Accidentally processing sentinel |

## Loop Checklist
1. **Initialize** control/accumulator variables.
2. **Test** the correct condition.
3. **Update** control variable inside the loop.
4. **Verify** first and last iteration.

## Common Patterns
- **Counter:** `i = i + 1`
- **Accumulator:** `sum = sum + value`
- **Min/Max:** initialize from first element, compare rest.
- **Sentinel:** read, check, process, read again.

## Related Examples
- [Beginner 05 - Simple Loop Counter](../examples/01-beginner/05-simple-loop-counter.fprg)
- [Intermediate 01 - Sum of N Numbers](../examples/02-intermediate/01-sum-of-n-numbers.fprg)
- [Tricky 01 - Off By One Loop](../examples/04-tricky/01-off-by-one-loop.fprg)
- [Tricky 03 - Infinite Loop Fix](../examples/04-tricky/03-infinite-loop-fix.fprg)
- [Tricky 05 - Sentinel Value Handling](../examples/04-tricky/05-sentinel-value-handling.fprg)