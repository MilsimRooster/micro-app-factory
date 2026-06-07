#!/usr/bin/env python3
"""Generate a portable static micro-app from a small idea JSON file."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from string import Template
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "assets" / "templates" / "static"
SUPPORTED_APP_TYPES = {
    "utility",
    "quiz",
    "calculator",
    "content-tool",
    "game",
    "landing",
}


@dataclass
class AppIdea:
    name: str
    app_type: str = "utility"
    description: str = "A tiny static browser app."
    audience: str = "people who want a small focused tool"
    features: list[str] = field(default_factory=list)
    style: str = "clean, readable, responsive"

    @classmethod
    def from_json(cls, payload: dict[str, Any]) -> "AppIdea":
        name = str(payload.get("name") or "Untitled Micro App").strip()
        app_type = str(payload.get("app_type") or "utility").strip().lower()
        if app_type not in SUPPORTED_APP_TYPES:
            app_type = "utility"
        features = payload.get("features") or []
        if not isinstance(features, list):
            features = [str(features)]
        clean_features = [str(item).strip() for item in features if str(item).strip()]
        return cls(
            name=name,
            app_type=app_type,
            description=str(payload.get("description") or cls.description).strip(),
            audience=str(payload.get("audience") or cls.audience).strip(),
            features=clean_features,
            style=str(payload.get("style") or cls.style).strip(),
        )


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "micro-app"


def html_escape(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def js_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def load_template(name: str) -> Template:
    return Template((TEMPLATE_DIR / name).read_text(encoding="utf-8"))


def feature_items(idea: AppIdea) -> str:
    items = idea.features or ["Fast local use", "No sign-in", "Shareable static files"]
    return "\n".join(f"<li>{html_escape(item)}</li>" for item in items[:6])


def build_markup(idea: AppIdea) -> str:
    if idea.app_type == "quiz":
        return """
<div class="quiz-options" id="quiz">
  <p class="eyebrow">Question <span id="questionNumber">1</span> of 3</p>
  <h2 id="questionText">Loading question...</h2>
  <div class="quiz-options" id="answers"></div>
  <button class="secondary" id="restartQuiz" hidden>Restart</button>
  <div class="result" id="result" hidden></div>
</div>
""".strip()
    if idea.app_type == "calculator":
        return """
<div class="controls two">
  <label>Starting value<input id="startValue" type="number" value="100"></label>
  <label>Multiplier<input id="multiplier" type="number" value="1.25" step="0.05"></label>
</div>
<div class="action-row">
  <button id="calculate">Calculate</button>
  <button class="secondary" id="reset">Reset</button>
</div>
<div class="result">
  <span class="status-label">Result</span>
  <div class="metric" id="calculatedValue">125</div>
</div>
""".strip()
    if idea.app_type == "content-tool":
        return """
<label for="sourceText">Input text</label>
<textarea id="sourceText" placeholder="Paste text or notes here"></textarea>
<div class="action-row">
  <button id="transform">Transform</button>
  <button class="secondary" id="copyResult">Copy result</button>
</div>
<div class="result" id="outputText" aria-live="polite">Your transformed output will appear here.</div>
""".strip()
    if idea.app_type == "game":
        return """
<div class="game-canvas" id="gameCanvas" tabindex="0" role="application" aria-label="Tiny reflex game">
  <canvas id="canvas" width="800" height="450"></canvas>
</div>
<div class="action-row">
  <button id="startGame">Start</button>
  <button class="secondary" id="resetGame">Reset</button>
</div>
<div class="result">
  <span class="status-label">Score</span>
  <div class="metric" id="score">0</div>
</div>
""".strip()
    if idea.app_type == "landing":
        return f"""
<h2>Why it exists</h2>
<p>{html_escape(idea.description)}</p>
<ul class="feature-list">
  {feature_items(idea)}
</ul>
<div class="action-row">
  <button id="primaryAction">Start here</button>
  <button class="secondary" id="secondaryAction">Save note</button>
</div>
<div class="result" id="landingResult" aria-live="polite">Choose an action to begin.</div>
""".strip()
    default_task = html_escape(idea.features[0] if idea.features else "Today's progress")
    return f"""
<div class="controls">
  <label for="taskInput">What do you want to track?</label>
  <input id="taskInput" value="{default_task}">
</div>
<div class="action-row">
  <button id="completeTask">Mark done</button>
  <button class="secondary" id="clearTask">Clear</button>
</div>
<div class="result">
  <span class="status-label">Progress</span>
  <div class="metric"><span id="completedCount">0</span></div>
  <p id="statusText">Nothing marked yet.</p>
</div>
""".strip()


def build_script(idea: AppIdea) -> str:
    features = idea.features or ["Make the first useful version", "Keep it simple", "Review the result"]
    if idea.app_type == "quiz":
        questions = [
            {
                "q": f"How useful is {idea.name} for you right now?",
                "a": ["Just curious", "Could help sometimes", "I would use this today"],
            },
            {
                "q": "What matters most in the first version?",
                "a": features[:3],
            },
            {
                "q": "How polished should the next pass be?",
                "a": ["Quick draft", "Public demo", "Production-ready"],
            },
        ]
        return f"""
const questions = {json.dumps(questions, ensure_ascii=False)};
let index = 0;
let score = 0;
const questionNumber = document.querySelector("#questionNumber");
const questionText = document.querySelector("#questionText");
const answers = document.querySelector("#answers");
const result = document.querySelector("#result");
const restartQuiz = document.querySelector("#restartQuiz");

function renderQuestion() {{
  const item = questions[index];
  questionNumber.textContent = String(index + 1);
  questionText.textContent = item.q;
  answers.innerHTML = "";
  item.a.forEach((answer, answerIndex) => {{
    const button = document.createElement("button");
    button.className = answerIndex === 0 ? "secondary" : "";
    button.textContent = answer;
    button.addEventListener("click", () => {{
      score += answerIndex + 1;
      index += 1;
      if (index >= questions.length) {{
        showResult();
      }} else {{
        renderQuestion();
      }}
    }});
    answers.appendChild(button);
  }});
}}

function showResult() {{
  answers.innerHTML = "";
  questionText.textContent = "Result";
  result.hidden = false;
  const label = score >= 8 ? "High fit" : score >= 5 ? "Worth testing" : "Light curiosity";
  result.textContent = `${{label}}: score ${{score}} of 9.`;
  restartQuiz.hidden = false;
}}

restartQuiz.addEventListener("click", () => {{
  index = 0;
  score = 0;
  result.hidden = true;
  restartQuiz.hidden = true;
  renderQuestion();
}});

renderQuestion();
""".strip()
    if idea.app_type == "calculator":
        return """
const startValue = document.querySelector("#startValue");
const multiplier = document.querySelector("#multiplier");
const calculatedValue = document.querySelector("#calculatedValue");
const calculate = document.querySelector("#calculate");
const reset = document.querySelector("#reset");

function updateResult() {
  const start = Number(startValue.value || 0);
  const factor = Number(multiplier.value || 0);
  calculatedValue.textContent = new Intl.NumberFormat().format(Math.round(start * factor * 100) / 100);
}

calculate.addEventListener("click", updateResult);
reset.addEventListener("click", () => {
  startValue.value = "100";
  multiplier.value = "1.25";
  updateResult();
});
updateResult();
""".strip()
    if idea.app_type == "content-tool":
        return f"""
const sourceText = document.querySelector("#sourceText");
const outputText = document.querySelector("#outputText");
const transform = document.querySelector("#transform");
const copyResult = document.querySelector("#copyResult");
const appName = {js_string(idea.name)};

transform.addEventListener("click", () => {{
  const raw = sourceText.value.trim();
  if (!raw) {{
    outputText.textContent = "Add a little source text first.";
    return;
  }}
  const bullets = raw
    .split(/\\n+/)
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => `- ${{line}}`);
  outputText.textContent = `${{appName}} draft:\\n${{bullets.join("\\n")}}`;
}});

copyResult.addEventListener("click", async () => {{
  await navigator.clipboard.writeText(outputText.textContent);
  copyResult.textContent = "Copied";
  setTimeout(() => (copyResult.textContent = "Copy result"), 1200);
}});
""".strip()
    if idea.app_type == "game":
        return """
const canvas = document.querySelector("#canvas");
const ctx = canvas.getContext("2d");
const scoreEl = document.querySelector("#score");
const startGame = document.querySelector("#startGame");
const resetGame = document.querySelector("#resetGame");
let player = { x: 80, y: 220, vy: 0 };
let target = { x: 680, y: 220 };
let score = 0;
let running = false;

function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#233323";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#80d890";
  ctx.beginPath();
  ctx.arc(target.x, target.y, 24, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(player.x, player.y, 32, 32);
}

function tick() {
  if (!running) return;
  player.vy += 0.4;
  player.y += player.vy;
  if (player.y > 390) {
    player.y = 390;
    player.vy = -8;
  }
  if (Math.abs(player.x - target.x) < 36 && Math.abs(player.y - target.y) < 36) {
    score += 1;
    scoreEl.textContent = String(score);
    target.y = 60 + Math.random() * 320;
  }
  draw();
  requestAnimationFrame(tick);
}

window.addEventListener("keydown", (event) => {
  if (event.code === "Space" || event.code === "ArrowUp") {
    player.vy = -9;
  }
});

startGame.addEventListener("click", () => {
  if (!running) {
    running = true;
    tick();
  }
});

resetGame.addEventListener("click", () => {
  score = 0;
  scoreEl.textContent = "0";
  player = { x: 80, y: 220, vy: 0 };
  running = false;
  draw();
});

draw();
""".strip()
    if idea.app_type == "landing":
        return f"""
const landingResult = document.querySelector("#landingResult");
document.querySelector("#primaryAction").addEventListener("click", () => {{
  landingResult.textContent = "Primary action selected. Next step: turn this into a real workflow.";
}});
document.querySelector("#secondaryAction").addEventListener("click", () => {{
  const note = {js_string(idea.name + " saved for review.")};
  localStorage.setItem("microAppNote", note);
  landingResult.textContent = note;
}});
""".strip()
    return """
const taskInput = document.querySelector("#taskInput");
const completeTask = document.querySelector("#completeTask");
const clearTask = document.querySelector("#clearTask");
const completedCount = document.querySelector("#completedCount");
const statusText = document.querySelector("#statusText");
let count = Number(localStorage.getItem("microAppCount") || 0);

function render() {
  completedCount.textContent = String(count);
  statusText.textContent = count === 0
    ? "Nothing marked yet."
    : `${taskInput.value} marked done ${count} time${count === 1 ? "" : "s"}.`;
}

completeTask.addEventListener("click", () => {
  count += 1;
  localStorage.setItem("microAppCount", String(count));
  render();
});

clearTask.addEventListener("click", () => {
  count = 0;
  localStorage.removeItem("microAppCount");
  render();
});

render();
""".strip()


def write_app(idea: AppIdea, output_root: Path) -> Path:
    app_dir = output_root / slugify(idea.name)
    (app_dir / "assets" / "css").mkdir(parents=True, exist_ok=True)
    (app_dir / "assets" / "js").mkdir(parents=True, exist_ok=True)
    (app_dir / "idea.json").write_text(
        json.dumps(idea.__dict__, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    index = load_template("index.html.tpl").substitute(
        name=html_escape(idea.name),
        description=html_escape(idea.description),
        audience=html_escape(idea.audience),
        app_type=html_escape(idea.app_type),
        app_type_label=html_escape(idea.app_type.replace("-", " ")),
        app_markup=build_markup(idea),
    )
    styles = load_template("styles.css.tpl").substitute()
    script = load_template("app.js.tpl").substitute(script=build_script(idea))

    (app_dir / "index.html").write_text(index + "\n", encoding="utf-8")
    (app_dir / "assets" / "css" / "styles.css").write_text(styles, encoding="utf-8")
    (app_dir / "assets" / "js" / "app.js").write_text(script + "\n", encoding="utf-8")
    (app_dir / "README.md").write_text(build_readme(idea), encoding="utf-8")
    return app_dir


def build_readme(idea: AppIdea) -> str:
    features = "\n".join(f"- {item}" for item in (idea.features or ["Open index.html"]))
    return f"""# {idea.name}

{idea.description}

## App Type

`{idea.app_type}`

## Audience

{idea.audience}

## Features

{features}

## Run

Open `index.html` in a browser, or serve the folder:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--idea", required=True, type=Path, help="Path to idea JSON.")
    parser.add_argument("--out", required=True, type=Path, help="Output parent directory.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    payload = json.loads(args.idea.read_text(encoding="utf-8"))
    idea = AppIdea.from_json(payload)
    app_dir = write_app(idea, args.out)
    print(app_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
