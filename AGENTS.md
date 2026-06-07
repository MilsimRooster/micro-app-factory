# Micro App Factory Agent Guide

## Project Shape

This repository is a Codex plugin folder. The required manifest is `.codex-plugin/plugin.json`, and the reusable workflow lives in `skills/micro-app-factory/SKILL.md`.

## Commands

Run these checks before handoff:

```bash
python -m py_compile scripts/generate_static_app.py scripts/qa_static_app.py scripts/build_receipt.py tests/test_micro_app_factory.py
python -m unittest discover -s tests -p "test*.py" -v
python scripts/generate_static_app.py --idea examples/writer-habit-tracker.json --out generated
python scripts/qa_static_app.py generated/writer-habit-tracker --format markdown --out generated/writer-habit-tracker/QA_REPORT.md
python scripts/build_receipt.py generated/writer-habit-tracker --qa generated/writer-habit-tracker/QA_REPORT.md
```

Validate the plugin and skill when Codex's local creator scripts are available:

```bash
python C:\Users\KDLEA\.codex\skills\.system\plugin-creator\scripts\validate_plugin.py .
python C:\Users\KDLEA\.codex\skills\.system\skill-creator\scripts\quick_validate.py skills\micro-app-factory
```

## Conventions

- Keep v1 static-first and dependency-light.
- Do not require deployment, auth, databases, payments, or API keys for generated apps.
- Keep `SKILL.md` focused; move details into `references/` when they grow.
- Treat QA reports and build receipts as first-class output.
- Do not claim a generated app is deployed unless an actual deploy command or plugin returns a URL.

