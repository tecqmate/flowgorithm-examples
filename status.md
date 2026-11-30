# Project Status - Flowgorithm Examples

**Last updated:** 2026-11-30  
**Repo:** `flowgorithm-examples`  
**Purpose:** Build a well-organized Flowgorithm learning repository with examples for all levels, tricky cases, knowledge base, user guide, and blog content.

## Goals
- [x] Create master tracker (`status.md`)
- [x] Create repository overview (`README.md`)
- [x] Build example folders by level (beginner/intermediate/advanced/tricky)
- [x] Add Flowgorithm `.fprg` examples with explanations and screenshots
- [x] Create knowledge base for concepts/reference
- [x] Create user guide for software users/clients
- [x] Create blog drafts for publishing
- [x] Add exercises, runtime test matrix, validation scripts, and CI
- [x] Verify structure is in sync and documented

## Current Structure (in sync)
```text
.
├── README.md
├── status.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── .gitignore
├── .github/workflows/validate.yml
├── examples/
│   ├── README.md
│   ├── 01-beginner/        # 8 .fprg + 8 .png + README
│   ├── 02-intermediate/    # 8 .fprg + 8 .png + README
│   ├── 03-advanced/        # 5 .fprg + 5 .png + README
│   └── 04-tricky/          # 8 .fprg + 8 .png + README
├── exercises/
│   ├── 01-beginner/README.md
│   ├── 02-intermediate/README.md
│   ├── 03-advanced/README.md
│   └── 04-tricky/README.md
├── tests/
│   └── runtime-test-matrix.md
├── scripts/
│   ├── validate_repo.py
│   ├── capture-window-screenshots.ps1
│   └── export-native-images.ps1
├── knowledge-base/         # 6 docs + README
├── user-guide/             # 4 docs + README
└── blog/                   # 3 drafts + README
```

## Content Status

| Area | Status | Notes |
|------|--------|-------|
| `status.md` | Complete | Master tracker; update on every future content change |
| `README.md` | Complete | Overview, structure, verification, maintenance commands |
| `examples/01-beginner` | Complete | 8 `.fprg` + 8 `.png` + enriched README |
| `examples/02-intermediate` | Complete | 8 `.fprg` + 8 `.png` + enriched README |
| `examples/03-advanced` | Complete | 5 `.fprg` + 5 `.png` + enriched README (recursive function) |
| `examples/04-tricky` | Complete | 8 `.fprg` + 8 `.png` + enriched README |
| `exercises/` | Complete | Level-based practice/challenge sets updated for new examples |
| `tests/runtime-test-matrix.md` | Complete | Sample I/O + edge cases for all 29 examples; runtime status tracked |
| `scripts/` + CI | Complete | `validate_repo.py`, screenshot helpers, GitHub Actions validation |
| `knowledge-base` | Complete | 6 docs + index; restored/recreated and cross-linked |
| `user-guide` | Complete | 4 docs + index |
| `blog` | Complete | 3 drafts cross-linked to examples/KB |

## Verification

- [x] Folder/file structure created as documented
- [x] All 29 `.fprg` files parse as XML; all contain `Main` (recursive example also contains `Fib`)
- [x] All 29 `.fprg` files have matching `.png` screenshots in the same folder
- [x] New examples opened in local Flowgorithm GUI (`C:\Users\admin\Documents\Flowgorithm\Flowgorithm.exe`) and screenshots captured
- [x] `python scripts/validate_repo.py` passes (XML, required files, screenshot presence, markdown links, status sections)
- [ ] **Manual runtime smoke test in Flowgorithm**: execute each example using [tests/runtime-test-matrix.md](./tests/runtime-test-matrix.md) and mark Pass/Fail. Screenshots confirm load/render, not runtime correctness.

## Design Principles
- **Progressive learning:** Beginner -> Intermediate -> Advanced -> Tricky.
- **Practical examples:** Each example has a clear objective, inputs/outputs, and learning point.
- **Sync first:** Every added file/folder should be reflected in this tracker.
- **No overreach:** Keep initial content high-quality and manageable; expand in future sessions.
- **Dual audience:** Useful for learners, instructors, developers, and end users/clients.

## Known Limitations / Next Steps
- **Runtime I/O not fully automated:** Flowgorithm GUI has no reliable CLI in this setup; runtime matrix is prepared but execution results are still `Not run`.
- **Screenshot method:** current PNGs are window captures; `scripts/export-native-images.ps1` is provided for cleaner native export, but menu automation may vary by Flowgorithm version/language.
- **Possible semantic differences:** validate in target Flowgorithm version for integer division, `ToReal/Char/Len`, 2D array syntax, and recursion depth/perf.
- **Next:** fill runtime matrix pass/fail, add Flowgorithm source-code exports for selected examples, add CI badge and more domain examples/quizzes.

## Session Log
### 2026-11-30 - Initial scaffold & content creation
- Inspected repository: empty git repo (no commits yet), no project files.
- Created `status.md` first as master tracker.
- Added `README.md`, full folder structure, 20 `.fprg` examples across 4 levels, knowledge base (6 docs), user guide (4 docs), and blog drafts (3 posts).

### 2026-11-30 - Flowgorithm GUI screenshots
- Located local Flowgorithm install: `C:\Users\admin\Documents\Flowgorithm\Flowgorithm.exe`.
- Automated GUI open + window capture via PowerShell/Win32; generated PNG screenshots.

### 2026-11-30 - Quality pass (approved full scope)
- Added repo polish, exercises, runtime test matrix, scripts/CI, tricky examples, docs cross-links.
- Validation passed at 23 `.fprg`.

### 2026-11-30 - More examples & fixes
- Identified missing `knowledge-base/` files and 6 missing screenshots from previous partial commit; restored/recreated knowledge base docs.
- Added 6 new examples with screenshots:
  - Beginner: `06-temperature-converter`, `07-simple-interest`, `08-largest-of-three`
  - Intermediate: `06-fibonacci-series`, `07-prime-number-check`, `08-linear-search`
- Updated level READMEs, `examples/README.md`, exercises, runtime test matrix, and status.
- Validation passed: `29 .fprg` files validated; docs/links/screenshots checked.
