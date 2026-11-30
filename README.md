# Flowgorithm Examples

A practical, organized collection of **Flowgorithm** examples for learners at every level, plus exercises, a knowledge base, user guide, blog drafts, and validation scripts.

> **Source of truth:** See [`status.md`](./status.md) for current progress, verification, and session updates.

## What's Inside

| Area | Purpose | Audience |
|------|---------|----------|
| [`examples/`](./examples/) | Runnable `.fprg` flowcharts by difficulty (with screenshots) | Learners, instructors |
| [`exercises/`](./exercises/) | Practice tasks and challenges by level | Learners |
| [`tests/`](./tests/) | Runtime test matrix / expected I/O checklist | Maintainers, QA |
| [`knowledge-base/`](./knowledge-base/) | Concept reference and debugging guidance | Learners, developers |
| [`user-guide/`](./user-guide/) | How to use this repo and Flowgorithm effectively | Users, clients, instructors |
| [`blog/`](./blog/) | Publish-ready draft posts | Content/community |
| [`scripts/`](./scripts/) | Validation and screenshot/export helpers | Maintainers |

## Learning Path

1. **Beginner** - I/O, variables, expressions, simple decisions, loops.
2. **Intermediate** - accumulators, factorials, arrays, menus, strings.
3. **Advanced** - binary search, bubble sort, recursion, 2D arrays, stack.
4. **Tricky** - off-by-one, integer division, infinite loops, `==` vs `=`, sentinels, bounds, float compare, precedence.

## Quick Start

1. Install [Flowgorithm](http://www.flowgorithm.org/).
2. Open any `.fprg` in [`examples/`](./examples/) with Flowgorithm.
3. Read the level `README.md` for objective, sample I/O, edge cases, and screenshot.
4. Run step-by-step and watch variables.
5. Try the matching [exercises](./exercises/) and check [tests/runtime-test-matrix.md](./tests/runtime-test-matrix.md).

## Repository Structure

```text
.
├── README.md
├── status.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── examples/
│   ├── 01-beginner/        # .fprg + .png + README
│   ├── 02-intermediate/
│   ├── 03-advanced/
│   └── 04-tricky/
├── exercises/
├── tests/
├── knowledge-base/
├── user-guide/
├── blog/
└── scripts/
```

## Quality & Verification

- `.fprg` files are XML-validated by `scripts/validate_repo.py`.
- Every example has a matching PNG screenshot in its folder.
- Runtime behavior should be smoke-tested in Flowgorithm GUI using [`tests/runtime-test-matrix.md`](./tests/runtime-test-matrix.md).
- Update [`status.md`](./status.md) in the same change for any add/rename/remove.

## For Maintainers

- See [CONTRIBUTING.md](./CONTRIBUTING.md).
- Run: `python scripts/validate_repo.py`
- Screenshot helpers: `scripts/capture-window-screenshots.ps1`, `scripts/export-native-images.ps1` (best-effort; native export menu may vary by Flowgorithm version).

## Future Enhancements
- Full automated runtime I/O harness (if Flowgorithm CLI/support becomes available)
- More domain-specific examples and quizzes
- CI workflow for validation and link checks