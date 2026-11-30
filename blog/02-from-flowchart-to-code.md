# From Flowchart to Code: Turning Flowgorithm Logic into Real Programs

**Status:** Draft  
**Audience:** Learners transitioning from Flowgorithm to Python/Java/C# etc.  
**Suggested tags:** flowgorithm, pseudocode, programming, algorithms, learning

## Why the Translation Matters
Flowcharts teach logic. Real-world projects require code. The bridge between them is understanding that **the logic stays the same** - only the syntax changes.

## A Mapping Mindset

| Flowgorithm | What it means | In code |
|-------------|---------------|---------|
| Declare | Create typed variable | `int sum;` / `sum = 0` depending on language |
| Input | Read user value | `input()` / `Scanner` / `Console.ReadLine()` |
| Output | Print value | `print()` / `System.out.println()` |
| Assign | Update variable | `sum = sum + i` |
| If/Else | Branch | `if (...) { ... } else { ... }` |
| While | Repeat | `while (...) { ... }` |
| Function | Reusable logic | function/method definition |

See the full mapping in [Pseudocode to Flowchart Mapping](../knowledge-base/pseudocode-to-flowchart-mapping.md).

## Walkthrough: Sum of N Numbers
Start with [Intermediate 01 - Sum of N Numbers](../examples/02-intermediate/01-sum-of-n-numbers.fprg).

**Logic:**
1. Input `n`
2. Set `sum = 0`, `i = 1`
3. While `i <= n`, add `i` to `sum`, increment `i`
4. Output `sum`

**Python equivalent (conceptual):**
```python
n = int(input("Enter N: "))
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1
print("Sum =", sum)
```

The structure is identical. That's the point.

## Common Translation Traps
- **Integer division:** behavior varies by language/type; be explicit.
- **String concatenation:** Flowgorithm uses `&`; languages vary.
- **Array indexing:** Flowgorithm arrays start at 0 - same as most languages, but always confirm.
- **Comparison vs assignment:** `==` vs `=` matters in most languages too.

## Practical Exercise
1. Pick any example from `examples/01-beginner/`.
2. Write pseudocode.
3. Export/view language code in Flowgorithm.
4. Re-implement manually in your target language.
5. Test with the same inputs.

## Closing
Flowgorithm is not "instead of coding" - it's "before coding with confidence." Once the flowchart is clear, code becomes translation, not guesswork.

*Related: [Examples](../examples/) | [Pseudocode to Flowchart Mapping](../knowledge-base/pseudocode-to-flowchart-mapping.md)*