# FAQ

## General
**Q: What is this repository for?**  
A: Learning and teaching Flowgorithm through organized examples, exercises, reference docs, and blog drafts.

**Q: Where should I start?**  
A: [Getting Started](./getting-started.md), then [Beginner examples](../examples/01-beginner/).

**Q: Do examples have visuals?**  
A: Yes. Each `.fprg` has a matching `.png` screenshot in the same folder and is embedded in level READMEs.

## Flowgorithm / Errors
**Q: Why does `5 / 2` give `2`?**  
A: Integer division. See [Tricky 02](../examples/04-tricky/02-integer-division-gotcha.fprg).

**Q: My loop never stops / misses last item / includes sentinel.**  
A: See [Tricky 01](../examples/04-tricky/01-off-by-one-loop.fprg), [Tricky 03](../examples/04-tricky/03-infinite-loop-fix.fprg), [Tricky 05](../examples/04-tricky/05-sentinel-value-handling.fprg).

**Q: Why is float comparison weird?**  
A: Use epsilon comparison. See [Tricky 07](../examples/04-tricky/07-floating-point-comparison.fprg).

## Verification & Contributing
**Q: Are examples runtime-tested?**  
A: Charts were XML-validated and GUI-opened for screenshots. Runtime I/O smoke tests are tracked in [tests/runtime-test-matrix.md](../tests/runtime-test-matrix.md).

**Q: I added/changed an example. What must I update?**  
A: Matching `.png`, level README row, test matrix row, related docs/links, and [`status.md`](../status.md). Run `python scripts/validate_repo.py`. See [CONTRIBUTING.md](../CONTRIBUTING.md).