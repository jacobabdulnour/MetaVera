"""Builds the static Metavera site into ../site/.
Edit content in content.py, then run: python3 build.py"""
import pathlib, re, shutil
from content import PAGES

SRC = pathlib.Path(__file__).parent
OUT = SRC.parent / "site"

PRACTICE = "Metavera"
EMAIL = "reception@metavera.com.au"
SITE_URL = "https://metavera.com.au"
CLINIKO_URL = "https://metavera.au5.cliniko.com/bookings"

def url(p):
    """Clean URL as Cloudflare Pages serves it (about.html -> /about)."""
    name = p["file"].removesuffix(".html")
    return SITE_URL + ("/" if name == "index" else "/" + name)

BRAND_MARK = """<img class="brand-mark" src="images/metavera-logo.png" width="34" height="34" alt="">"""

NAV = [
    ("How it works", "index.html#how", "home"),
    ("Fees", "index.html#fees", "home"),
    ("Is it right for you?", "index.html#suitability", "home"),
    ("FAQ", "index.html#faq", "home"),
    ("About", "about.html", "about"),
]

def layout(p):
    nav = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == p["key"] and key != "home" else ""}>{label}</a>'
        for label, href, key in NAV
    )
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="{url(p)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<meta name="theme-color" content="#2f4a2c">
<script>/* Dark mode 7pm–7am in the visitor's local time, light mode otherwise */(function(){{var h=new Date().getHours();document.documentElement.setAttribute("data-theme",(h>=19||h<7)?"dark":"light");}})();</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="{PRACTICE}">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{url(p)}">
<meta property="og:image" content="{SITE_URL}/images/og-image.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600;12..96,700&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<!-- Analytics: add a cookie-free script here at launch (e.g. Cloudflare Web Analytics or Plausible). No ad pixels. -->
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">{BRAND_MARK}<span>{PRACTICE}</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {nav}
      <a class="btn btn-primary js-book" href="/book" target="_blank" rel="noopener">Book now</a>
    </nav>
  </div>
</header>
<main id="main">
{p["body"]}
</main>
<div class="emergency"><div class="wrap"><strong>Not for emergencies.</strong> If you need urgent help, call <strong>000</strong>. For crisis support, call Lifeline on <strong>13 11 14</strong>.</div></div>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="stack">
        <a class="brand" href="index.html">{BRAND_MARK}<span>{PRACTICE}</span></a>
        <p>Doctor-led weight management by video, Australia-wide.<br>Appointments available, including evenings and weekends.</p>
        <p>Email: <a class="js-email" href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
      <div>
        <h3>Practice</h3>
        <ul>
          <li><a href="index.html#how">How it works</a></li>
          <li><a href="index.html#fees">Fees</a></li>
          <li><a href="about.html">About the doctor</a></li>
        </ul>
      </div>
      <div>
        <h3>Policies</h3>
        <ul>
          <li><a href="privacy.html">Privacy policy</a></li>
          <li><a href="terms.html">Terms of use</a></li>
          <li><a href="telehealth-consent.html">Telehealth consent</a></li>
          <li><a href="complaints.html">Feedback and complaints</a></li>
        </ul>
      </div>
    </div>
    <p class="fine">© 2026 {PRACTICE}. ABN 56 848 139 288. Consultations are provided by Dr Jacob Abdulnour, AHPRA registration MED0002776264. Information on this site is general and isn't a substitute for advice from your own doctor.</p>
  </div>
</footer>
<div class="mobile-book"><span>Video consults · days, evenings &amp; weekends</span><a class="btn btn-primary js-book" href="/book" target="_blank" rel="noopener">Book now</a></div>
<div class="toast" id="toast" role="status" hidden></div>
<script src="site.js"></script>
</body>
</html>
"""

NOT_FOUND = {"file": "404.html", "key": "404", "title": f"Page not found · {PRACTICE}",
             "desc": "Page not found.", "body": """
<div class="wrap"><div class="page-head" style="padding-bottom:96px">
<p class="eyebrow">Error 404</p><h1 style="margin-top:12px;font-size:clamp(2rem,4.4vw,3rem)">We couldn't find that page</h1>
<p class="lede">It may have moved. Try the <a href="/">home page</a>.</p>
</div></div>"""}

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 64 64"><image width="64" height="64" xlink:href="data:image/png;base64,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"/></svg>
"""

HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
  Strict-Transport-Security: max-age=31536000
"""

BOOK_PAGE = f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Book an appointment · {PRACTICE}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta http-equiv="refresh" content="2;url={CLINIKO_URL}">
<style>
  body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; background: #f5f2ec; color: #1c2b1b;
         font-family: "Figtree", system-ui, -apple-system, "Segoe UI", sans-serif; padding: 24px; text-align: center; }}
  @media (prefers-color-scheme: dark) {{ body {{ background: #101810; color: #e8ece3; }} a {{ color: #9db889; }} }}
  p {{ font-size: 1.1rem; margin: 0 0 12px; }}
  a {{ color: #2f4a2c; text-underline-offset: 3px; }}
</style>
</head>
<body>
<main>
  <p>Taking you to our booking page…</p>
  <p><a href="{CLINIKO_URL}">Continue to booking</a></p>
</main>
<script>setTimeout(function () {{ location.replace("{CLINIKO_URL}"); }}, 600);</script>
</body>
</html>
"""

def main():
    OUT.mkdir(exist_ok=True)
    for p in PAGES:
        (OUT / p["file"]).write_text(layout(p), encoding="utf-8")
    # 404 is served at any path, so its links must be root-relative
    html404 = re.sub(r'<link rel="canonical"[^>]*>\n|<meta property="og:url"[^>]*>\n', '', layout(NOT_FOUND))
    html404 = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)', r'\1="/', html404)
    (OUT / "404.html").write_text(html404, encoding="utf-8")
    for f in ("styles.css", "site.js"):
        shutil.copy(SRC / f, OUT / f)
    shutil.copytree(SRC / "images", OUT / "images", dirs_exist_ok=True)
    (OUT / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (OUT / "book.html").write_text(BOOK_PAGE, encoding="utf-8")
    (OUT / "_headers").write_text(HEADERS, encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    urls = "\n".join(f"  <url><loc>{url(p)}</loc></url>" for p in PAGES)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8")
    print("Built", len(PAGES) + 1, "pages into", OUT)

if __name__ == "__main__":
    main()
