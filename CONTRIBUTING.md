# Contributing

Thanks for helping improve Flowgorithm Examples.

## What to contribute
- New `.fprg` examples (with clear learning objective)
- Fixes to existing examples or docs
- Exercises, quizzes, and test cases
- Knowledge base/user guide/blog improvements
- Scripts/checks for validation

## Workflow
1. **Check `status.md` first** - understand current scope and what's done.
2. **Keep changes in sync** - any add/rename/remove must be reflected in:
   - relevant folder `README.md`
   - `status.md` (structure, status table, session log)
   - cross-links where appropriate
3. **Follow naming** - `NN-descriptive-name.fprg` and matching `NN-descriptive-name.png`.
4. **Document examples** - include objective, inputs, expected output, edge cases, and learning point.
5. **Validate** - run `python scripts/validate_repo.py` (or equivalent checks) before submitting.

## Example quality bar
- Small, readable, single-concept where possible.
- Clear variable names and comments for non-obvious logic.
- Input prompts and outputs are explicit.
- Include at least one edge case in docs/test matrix.
- For tricky examples, explain both the pitfall and the fix.

## Pull request checklist
- [ ] Files named consistently
- [ ] Level README updated
- [ ] `status.md` updated
- [ ] `.fprg` opens in Flowgorithm
- [ ] Screenshot/chart image updated (native export preferred)
- [ ] Test matrix row added/updated
- [ ] No broken markdown links
