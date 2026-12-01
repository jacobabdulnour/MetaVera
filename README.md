# Metavera website

Static site for Metavera, hosted on Cloudflare Workers (static assets).

- `src/` holds the source: page content (`content.py`), layout (`build.py`), styles and script.
- `site/` is the built website that Cloudflare serves. Don't edit it by hand.

To change the site, edit files in `src/`, then run:

```
python3 src/build.py
```

Commit and push both `src/` and `site/`. Cloudflare deploys the push automatically using `wrangler.jsonc`, which serves the `site/` folder and uses `404.html` for missing pages.

The booking link (Cliniko) is set in `src/site.js` (`BOOKING_URL`) and on each Book button in `src/build.py` and `src/content.py`.

## Coming-soon mode

The full site is live. To hide it behind the holding page again, build it with `python3 src/holding.py`, then in `wrangler.jsonc` set `"directory": "holding"` and `"not_found_handling": "single-page-application"`, and push.
