#!/usr/bin/env python3
"""Run deterministic QA checks against a generated static micro-app."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from pathlib import Path


REQUIRED_FILES = [
    "index.html",
    "assets/css/styles.css",
    "assets/js/app.js",
    "README.md",
]


@dataclass
class QaReport:
    passed: bool
    missing_files: list[str] = field(default_factory=list)
    metadata_errors: list[str] = field(default_factory=list)
    link_errors: list[str] = field(default_factory=list)
    script_errors: list[str] = field(default_factory=list)
    responsive_errors: list[str] = field(default_factory=list)
    accessibility_warnings: list[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        status = "pass" if self.passed else "fail"
        sections = [f"# QA Report\n\nStatus: **{status}**\n"]
        for title, values in [
            ("Missing Files", self.missing_files),
            ("Metadata Errors", self.metadata_errors),
            ("Link Errors", self.link_errors),
            ("Script Errors", self.script_errors),
            ("Responsive Errors", self.responsive_errors),
            ("Accessibility Warnings", self.accessibility_warnings),
        ]:
            sections.append(f"## {title}\n")
            if values:
                sections.extend(f"- {value}\n" for value in values)
            else:
                sections.append("- None\n")
        return "\n".join(sections)


class StaticHtmlParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.in_title = False
        self.meta: dict[str, str] = {}
        self.links: list[str] = []
        self.headings = 0
        self.controls = 0
        self.landmarks = 0
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = {key: value or "" for key, value in attrs}
        if tag == "title":
            self.in_title = True
        if tag == "meta":
            key = attr.get("name") or attr.get("property")
            if key:
                self.meta[key] = attr.get("content", "")
        if tag == "a" and attr.get("href"):
            self.links.append(attr["href"])
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings += 1
        if tag in {"button", "input", "textarea", "select"}:
            self.controls += 1
        if tag in {"main", "nav", "header", "footer"} or attr.get("role") in {
            "main",
            "navigation",
            "banner",
            "contentinfo",
            "application",
        }:
            self.landmarks += 1
        if attr.get("id"):
            self.ids.add(attr["id"])

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data.strip()


def check_files(root: Path, report: QaReport) -> None:
    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            report.missing_files.append(rel)


def check_html(root: Path, report: QaReport) -> StaticHtmlParser | None:
    index = root / "index.html"
    if not index.is_file():
        return None
    parser = StaticHtmlParser()
    parser.feed(index.read_text(encoding="utf-8"))
    if not parser.title:
        report.metadata_errors.append("Missing <title>.")
    if not parser.meta.get("description"):
        report.metadata_errors.append("Missing meta description.")
    if "width=device-width" not in parser.meta.get("viewport", ""):
        report.metadata_errors.append("Missing responsive viewport metadata.")
    if parser.headings == 0:
        report.accessibility_warnings.append("No heading tags found.")
    if parser.controls == 0:
        report.accessibility_warnings.append("No interactive controls found.")
    if parser.landmarks == 0:
        report.accessibility_warnings.append("No landmark element or role found.")
    for href in parser.links:
        if href.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        if href.startswith("#"):
            if href[1:] not in parser.ids:
                report.link_errors.append(f"Broken anchor link: {href}")
            continue
        target = (root / href).resolve()
        try:
            target.relative_to(root.resolve())
        except ValueError:
            report.link_errors.append(f"Link escapes app root: {href}")
            continue
        if not target.exists():
            report.link_errors.append(f"Missing linked file: {href}")
    return parser


def check_css(root: Path, report: QaReport) -> None:
    css = root / "assets" / "css" / "styles.css"
    if not css.is_file():
        return
    content = css.read_text(encoding="utf-8")
    if "@media" not in content:
        report.responsive_errors.append("CSS does not include a responsive media query.")
    if ":focus-visible" not in content:
        report.accessibility_warnings.append("CSS does not include visible focus styling.")


def check_js(root: Path, report: QaReport) -> None:
    js = root / "assets" / "js" / "app.js"
    if not js.is_file():
        return
    node = shutil.which("node")
    if not node:
        report.script_errors.append("Node is not available, so JavaScript syntax was not checked.")
        return
    result = subprocess.run(
        [node, "--check", str(js)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        report.script_errors.append((result.stderr or result.stdout).strip())


def run_qa(root: Path) -> QaReport:
    report = QaReport(passed=False)
    check_files(root, report)
    check_html(root, report)
    check_css(root, report)
    check_js(root, report)
    report.passed = not (
        report.missing_files
        or report.metadata_errors
        or report.link_errors
        or report.script_errors
        or report.responsive_errors
    )
    return report


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app_dir", type=Path)
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--out", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    report = run_qa(args.app_dir)
    output = (
        report.to_markdown()
        if args.format == "markdown"
        else json.dumps(asdict(report), indent=2)
    )
    if args.out:
        args.out.write_text(output + "\n", encoding="utf-8")
    else:
        print(output)
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
