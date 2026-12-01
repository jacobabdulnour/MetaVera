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

BRAND_MARK = """<svg class="brand-mark" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M8 17h16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="16" cy="17" r="2.6" fill="currentColor"/></svg>"""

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
<meta name="theme-color" content="#0e5c57">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{PRACTICE}">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{url(p)}">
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

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="16" cy="16" r="14" fill="#f5f2ec" stroke="#0e5c57" stroke-width="2.6"/><path d="M8 17h16" stroke="#0e5c57" stroke-width="2.6" stroke-linecap="round"/><circle cx="16" cy="17" r="3" fill="#0e5c57"/></svg>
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
  body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; background: #f5f2ec; color: #13302e;
         font-family: "Figtree", system-ui, -apple-system, "Segoe UI", sans-serif; padding: 24px; text-align: center; }}
  @media (prefers-color-scheme: dark) {{ body {{ background: #0d1918; color: #e6eeec; }} a {{ color: #63b5ab; }} }}
  p {{ font-size: 1.1rem; margin: 0 0 12px; }}
  a {{ color: #0e5c57; text-underline-offset: 3px; }}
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
