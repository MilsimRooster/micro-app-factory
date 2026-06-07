# micro-app-factory Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a shareable Codex plugin that turns a rough idea into a portable static micro-app with QA and build receipts.

**Architecture:** The plugin packages one focused skill. The skill orchestrates idea intake and the "Build it" approval gate, while deterministic Python scripts generate static files, validate the output, and write a receipt.

**Tech Stack:** Codex plugin manifest, Codex skill, standard-library Python scripts, static HTML/CSS/JS templates, unittest/pytest-compatible tests, optional Node for JavaScript syntax QA.

---

### Task 1: Plugin Shell

**Files:**
- Create: `.codex-plugin/plugin.json`
- Create: `skills/micro-app-factory/SKILL.md`
- Create: `skills/micro-app-factory/agents/openai.yaml`

- [x] Scaffold plugin manifest with stable kebab-case plugin name.
- [x] Add one focused skill with explicit trigger scope and "Build it" gate.
- [x] Add UI metadata for Codex app display.

### Task 2: Deterministic Scripts

**Files:**
- Create: `scripts/generate_static_app.py`
- Create: `scripts/qa_static_app.py`
- Create: `scripts/build_receipt.py`

- [x] Implement idea JSON parsing and supported app type defaults.
- [x] Generate dependency-free static app files.
- [x] Validate required files, metadata, links, responsive CSS, and JavaScript syntax.
- [x] Write build receipts from app metadata and QA output.

### Task 3: Templates, Examples, Tests, and Docs

**Files:**
- Create: `assets/templates/static/*`
- Create: `examples/*.json`
- Create: `tests/test_micro_app_factory.py`
- Create: `README.md`
- Create: `LICENSE`

- [x] Add reusable static templates.
- [x] Add example app idea inputs.
- [x] Add script-level tests covering generation, QA, receipts, and fallback behavior.
- [x] Add public README with install/use shape.

### Task 4: Verification and Git

**Files:**
- Modify: generated artifacts only during verification

- [x] Run Python compile checks.
- [x] Run tests.
- [x] Generate example apps.
- [x] Run QA and receipt scripts on example apps.
- [x] Validate plugin manifest.
- [x] Initialize git repo and commit.
