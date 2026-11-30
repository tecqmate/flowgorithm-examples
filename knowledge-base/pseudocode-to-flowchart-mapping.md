# Pseudocode to Flowchart Mapping

Use this to translate between pseudocode, Flowgorithm flowcharts, and eventual code.

## Mapping Table

| Concept | Pseudocode | Flowgorithm Shape/Action | Notes |
|---------|------------|--------------------------|-------|
| Start/End | `START` / `END` | `Main` function body | Entry point |
| Declare | `DECLARE x AS INTEGER` | Declare symbol | Set type and array size |
| Input | `INPUT x` | Input symbol | Prompts user |
| Output | `OUTPUT x` | Output symbol | `&` concatenates |
| Assignment | `SET sum = sum + i` | Assign symbol | `=` in Flowgorithm |
| If/Else | `IF ... THEN ... ELSE ... ENDIF` | If diamond | True/False branches |
| While | `WHILE condition DO ... ENDWHILE` | While loop | Condition checked before body |
| Function call | `result = Fib(n)` | Call/assign expression | Define function separately |
| Return | `RETURN value` | Assign to function return variable | Flowgorithm uses function var |

## Example: Sum 1..N

**Pseudocode**
```text
START
  DECLARE n, i, sum AS INTEGER
  INPUT n
  sum = 0
  i = 1
  WHILE i <= n DO
    sum = sum + i
    i = i + 1
  ENDWHILE
  OUTPUT sum
END
```

**Flowgorithm equivalent:** [Intermediate 01 - Sum of N Numbers](../examples/02-intermediate/01-sum-of-n-numbers.fprg)

## Translation Tips
- Keep logic identical; only representation changes.
- Be explicit about types when moving to typed languages.
- Watch operator differences (`==` vs `=`, `&` concatenation, integer division).