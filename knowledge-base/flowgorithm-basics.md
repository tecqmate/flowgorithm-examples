# Flowgorithm Basics

## What is Flowgorithm?
Flowgorithm is a graphical tool for creating, running, and debugging flowcharts. It helps learners focus on **logic** before syntax-heavy programming languages.

## Core Flowchart Symbols

| Symbol | Purpose | Example |
|--------|---------|---------|
| Output | Display text/value | `Output "Hello"` |
| Input | Read user value | `Input name` |
| Declare | Create variable | `Integer count` |
| Assign | Set/change value | `count = count + 1` |
| If | Branch on condition | `if x > 0` |
| While | Repeat while true | `while i <= n` |
| Call | Invoke function | `result = Fib(n)` |
| Comment | Explain logic | "Validate input" |

## Execution Model
- Flow starts at `Main`.
- Steps execute top-to-bottom unless a branch/loop/call changes flow.
- Watch variables in Flowgorithm's variable window.
- Loops repeat until their condition becomes false.

## Good Practices
- **Name clearly:** `totalMarks`, not `x1`.
- **Declare early:** keep declarations visible.
- **One job per step:** avoid complex one-liners when learning.
- **Comment intent:** explain why, not obvious what.
- **Test edge cases:** 0, negative, empty, max size, invalid choice.

## Related Examples
- [Beginner 01 - Hello World](../examples/01-beginner/01-hello-world.fprg)
- [Beginner 02 - Simple Addition](../examples/01-beginner/02-simple-addition.fprg)