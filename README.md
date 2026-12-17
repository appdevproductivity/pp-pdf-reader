# P&P Apps website

One MkDocs project for **https://pp-pdf-reader.com/**. The domain stays the same; the home page introduces all four apps.

## Structure

```text
website/
  mkdocs.yml                 # Single site configuration
  requirements.txt           # Build dependencies
  docs/
    index.md                 # Shared P&P Apps home page
    pdf-reader/              # Reader overview, guides, screenshots, and published video assets
    notebook/                # Notebook overview and guide
    agenda/                  # Agenda overview and guide
    references/              # References overview and guide
    assets/                  # Shared icons and Notebook media
    contact.md               # Shared support form
    privacy-policy.md        # Policy for all four apps
    terms-of-use.md           # Terms for all four apps
    CNAME                    # pp-pdf-reader.com
    stylesheets/             # Separate styles preserve each existing app layout
    javascripts/             # Shared video player
  overrides/                 # Shared header, page styling, and legacy redirects
  videos/
    pp-pdf-reader/            # Original recordings, edits, and previous versions
    pp-notebook/              # Notebook video archive
  scripts/check-links.py     # Checks generated page and media links
  .github/workflows/         # Existing GitHub Pages deployment workflow
  site/                      # Generated build; do not edit
```

The old `master/` and `P&P PDF Reader (ios)/` projects have been merged here. The original PDF Reader Git repository and remote are preserved at this root, including its existing local changes. App source folders elsewhere in `appdev` are unrelated to this project and must not be modified during website work.

## Public routes

- `/`: shared P&P Apps landing page.
- `/pdf-reader/`: PDF Reader overview; guides live below this route.
- `/notebook/`: Notebook overview; `/notebook/guide/` is its guide.
- `/agenda/` and `/references/`: overviews with guides under each route.
- `/contact/`, `/privacy-policy/`, `/terms-of-use/`: shared pages.
- `/eink-devices/`: tested e-ink devices.

Old Reader routes such as `/learn-how-to-use/` and `/01-PDF-view/` redirect to their new `/pdf-reader/` locations while preserving fragments. `/notebook-guide/` and `/notebook-highlights/` also redirect. The root URL now shows all four apps.

## Local development

Run commands from this directory:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m mkdocs serve --dev-addr 127.0.0.1:8001
```

One preview server serves the entire site. Open `http://127.0.0.1:8001/`, `/pdf-reader/`, or `/notebook/`.

## Validation and publication

```sh
.venv/bin/python -m mkdocs build --strict
.venv/bin/python scripts/check-links.py site
```

The existing GitHub repository is `appdevproductivity/pp-pdf-reader`. Its workflow publishes this whole project to GitHub Pages after a push to `main`. `docs/CNAME` keeps the domain `pp-pdf-reader.com`. Local edits and previews do not publish automatically; review changes before committing and pushing.

## Video workflow

The user records; edit the recording, add concise legends and illustrative touch cues, review the edit, and then add the approved export to the matching app page. See `videos/README.md`. Preserve originals and earlier edits under the app-specific video archive. Only final playback assets go under `docs/`; recordings and previous cuts stay outside the published site.
