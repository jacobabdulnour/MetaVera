"""Builds the 'coming soon' holding page into ../holding/.
While wrangler.jsonc points assets.directory at "holding", this is the only
thing the public can see; every URL shows it. To launch the full site, change
assets.directory back to "site" (and not_found_handling to "404-page")."""
import pathlib

OUT = pathlib.Path(__file__).parent.parent / "holding"

PAGE = """<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Metavera · Coming soon</title>
<meta name="description" content="Metavera: doctor-led weight management by video, Australia-wide. Coming soon.">
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0e5c57">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    --paper: #f5f2ec; --ink: #13302e; --muted: #566866; --teal: #0e5c57; --line: #d8d2c7;
    --font-display: "Bricolage Grotesque", "Figtree", system-ui, sans-serif;
    --font-body: "Figtree", system-ui, -apple-system, "Segoe UI", sans-serif;
    color-scheme: light;
  }
  @media (prefers-color-scheme: dark) {
    :root { --paper: #0d1918; --ink: #e6eeec; --muted: #9db0ad; --teal: #63b5ab; --line: #284039; color-scheme: dark; }
  }
  * { box-sizing: border-box; }
  html, body { height: 100%; }
  body {
    margin: 0; background: var(--paper); color: var(--ink); font-family: var(--font-body);
    display: grid; place-items: center; padding: 32px 20px;
    -webkit-font-smoothing: antialiased;
  }
  main { max-width: 560px; width: 100%; display: grid; gap: 28px; }
  .brand { display: flex; align-items: center; gap: 12px; font-family: var(--font-display); font-weight: 700; font-size: 1.4rem; letter-spacing: -0.02em; color: var(--ink); }
  .brand svg { width: 34px; height: 34px; color: var(--teal); }
  h1 { font-family: var(--font-display); font-weight: 600; font-size: clamp(2.4rem, 8vw, 3.6rem); line-height: 1.05; letter-spacing: -0.03em; margin: 0; text-wrap: balance; }
  h1 span { color: var(--teal); }
  p { margin: 0; font-size: 1.1rem; line-height: 1.6; color: var(--muted); }
  .contact { padding-top: 20px; border-top: 1px solid var(--line); font-size: 0.98rem; }
  a { color: var(--teal); text-underline-offset: 3px; }
  a:focus-visible { outline: 3px solid var(--teal); outline-offset: 3px; border-radius: 4px; }
  .fine { font-size: 0.85rem; }
</style>
</head>
<body>
<main>
  <div class="brand"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M8 17h16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="16" cy="17" r="2.6" fill="currentColor"/></svg>Metavera</div>
  <h1>Coming <span>soon.</span></h1>
  <p>Doctor-led weight management by video, Australia-wide. We're getting ready to open.</p>
  <div class="contact">
    <p>Questions in the meantime? Email <a href="mailto:reception@metavera.com.au">reception@metavera.com.au</a></p>
  </div>
  <p class="fine">Not for emergencies. If you need urgent help, call 000.</p>
</main>
</body>
</html>
"""

def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(PAGE, encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    favicon = OUT.parent / "site" / "favicon.svg"
    if favicon.exists():
        (OUT / "favicon.svg").write_bytes(favicon.read_bytes())
    print("Built holding page into", OUT)

if __name__ == "__main__":
    main()
