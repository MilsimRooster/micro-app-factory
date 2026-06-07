:root {
  color-scheme: light;
  --bg: #f6f7f2;
  --ink: #172018;
  --muted: #667267;
  --panel: #ffffff;
  --accent: #1f8f55;
  --accent-dark: #126137;
  --line: #d8ded5;
  --shadow: 0 18px 50px rgba(25, 38, 28, 0.12);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-height: 100vh;
  background: linear-gradient(135deg, #f8faf3 0%, #eef4ec 52%, #f5efe1 100%);
  color: var(--ink);
}

button,
input,
textarea,
select {
  font: inherit;
}

button {
  border: 0;
  border-radius: 8px;
  background: var(--accent);
  color: #ffffff;
  cursor: pointer;
  font-weight: 700;
  padding: 0.85rem 1rem;
}

button.secondary {
  background: #e8efe8;
  color: var(--accent-dark);
}

button:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible {
  outline: 3px solid rgba(31, 143, 85, 0.35);
  outline-offset: 2px;
}

.app-shell {
  width: min(1080px, calc(100% - 32px));
  margin: 0 auto;
  padding: 32px 0;
}

.hero {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 280px;
  gap: 24px;
  align-items: end;
  margin-bottom: 24px;
}

.app-type {
  color: var(--accent-dark);
  font-size: 0.78rem;
  font-weight: 800;
  letter-spacing: 0.08em;
  margin: 0 0 10px;
  text-transform: uppercase;
}

h1 {
  font-size: clamp(2rem, 4vw, 4rem);
  letter-spacing: 0;
  line-height: 1;
  margin: 0;
}

.lede {
  color: var(--muted);
  font-size: 1.08rem;
  line-height: 1.6;
  max-width: 720px;
}

.status-panel,
.workspace {
  background: rgba(255, 255, 255, 0.88);
  border: 1px solid var(--line);
  border-radius: 8px;
  box-shadow: var(--shadow);
}

.status-panel {
  padding: 18px;
}

.status-label,
label,
.eyebrow {
  color: var(--muted);
  display: block;
  font-size: 0.78rem;
  font-weight: 800;
  letter-spacing: 0.06em;
  margin-bottom: 8px;
  text-transform: uppercase;
}

.workspace {
  padding: 24px;
}

.controls,
.result-row,
.action-row,
.quiz-options,
.feature-list {
  display: grid;
  gap: 12px;
}

.controls.two {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.action-row {
  grid-template-columns: repeat(2, max-content);
  margin-top: 16px;
}

input,
textarea,
select {
  border: 1px solid var(--line);
  border-radius: 8px;
  color: var(--ink);
  padding: 0.85rem 0.95rem;
  width: 100%;
}

textarea {
  min-height: 150px;
  resize: vertical;
}

.result {
  background: #f3f8f1;
  border: 1px solid #cfe0cc;
  border-radius: 8px;
  margin-top: 18px;
  padding: 18px;
}

.metric {
  font-size: 2.6rem;
  font-weight: 850;
  line-height: 1;
}

.feature-list {
  grid-template-columns: repeat(3, minmax(0, 1fr));
  list-style: none;
  margin: 18px 0 0;
  padding: 0;
}

.feature-list li {
  background: #f8faf7;
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 14px;
}

.game-canvas {
  aspect-ratio: 16 / 9;
  background: #162016;
  border-radius: 8px;
  display: grid;
  overflow: hidden;
  place-items: center;
}

@media (max-width: 760px) {
  .app-shell {
    width: min(100% - 24px, 1080px);
    padding: 20px 0;
  }

  .hero,
  .controls.two,
  .feature-list {
    grid-template-columns: 1fr;
  }

  .action-row {
    grid-template-columns: 1fr;
  }

  button {
    width: 100%;
  }
}

