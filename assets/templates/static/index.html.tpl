<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="$description">
  <title>$name</title>
  <link rel="stylesheet" href="assets/css/styles.css">
</head>
<body data-app-type="$app_type">
  <main class="app-shell">
    <section class="hero" aria-labelledby="app-title">
      <div>
        <p class="app-type">$app_type_label</p>
        <h1 id="app-title">$name</h1>
        <p class="lede">$description</p>
      </div>
      <div class="status-panel" aria-live="polite">
        <span class="status-label">Audience</span>
        <strong>$audience</strong>
      </div>
    </section>
    <section class="workspace" aria-label="$name workspace">
      $app_markup
    </section>
  </main>
  <script src="assets/js/app.js"></script>
</body>
</html>

