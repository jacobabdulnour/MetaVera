# Metavera website

Static site for Metavera, hosted on Cloudflare Pages.

- `src/` holds the source: page content (`content.py`), layout (`build.py`), styles and script.
- `site/` is the built website that Cloudflare serves. Don't edit it by hand.

To change the site, edit files in `src/`, then run:

```
python3 src/build.py
```

Commit and push both `src/` and `site/`. Cloudflare deploys the push automatically.

Cloudflare Pages settings: framework **None**, build command **empty**, output directory **site**.

The booking link (Cliniko) is set in `src/site.js` (`BOOKING_URL`) and on each Book button in `src/build.py` and `src/content.py`.
