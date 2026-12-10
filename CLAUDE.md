# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A static study site that condenses the Palo Alto Networks portfolio, Unit 42 included, into one page per product.
It is published from `github.com/mvu-panw/palo_guide`, a **public** repo, through GitHub Pages
(`.github/workflows/pages.yml` uploads the repo root on every push to `main`). Pages must have
**Settings → Pages → Source** set to **GitHub Actions**.

This folder is its own git repo inside `~/palo_guide`, which is **not** a git repo and holds vendor PDFs, some of them
partner-only. Never copy anything from the parent folder (PDFs, extracted text, the `expert/` corpus) into this repo.
Summarize in your own words and link the public docs page.

## Build

The HTML is generated, then committed:

```bash
python3 src/build.py          # writes index.html, <area>.html, licensing.html, reference-architectures.html, products/<slug>.html
python3 -m http.server 8080
```

- `src/content/__init__.py` defines `CATEGORIES` (the nav areas, in order) and `CHECKED` (the date shown in the footer).
  The product lists come from one module per area: `network`, `sase`, `ai`, `cloud`, `secops`, `identity`, `unit42`.
  The licensing overview page body is in `licensing.py`.
- Each product is a dict. The required sections are `summary`, `analogy`, `design`, `license_model` and `licensing`;
  the optional ones are `capabilities`, `sizing_table`, `license_table`, `chips` and `related`. The module docstring in
  `content/__init__.py` lists every key. Values are trusted HTML fragments.
- `license_model` is one line. It appears on the product page, the product cards, and the licensing-page table.
- `build.py` asserts that every `related` slug exists, and it deletes `products/*.html` files for removed products.
- Product page sections always appear in this order: What it does, The analogy, Design and sizing, How it's licensed,
  Reference architectures, Related products, Sources.

## Reference architectures and diagrams

- `src/content/guides.py` is the public reference-architecture catalog (144 guides), generated from the feed behind
  paloaltonetworks.com/resources/reference-architectures. Guide URLs are `https://www.paloaltonetworks.com/resources/guides/<slug>`;
  a missing slug returns 404, so the HTTP status is enough to verify one.
- `src/content/architectures.py` holds `DIAGRAMS` (logical diagram specs), `ARCH` (per product: diagram ids, design notes
  summarized from the guides, guide slugs, extra sources) and `PATTERNS` (cross-product diagrams for
  `reference-architectures.html`). Guides listed for a product are added to its Sources automatically.
- `src/diagram.py` renders a spec to inline SVG themed by CSS variables (light and dark). It prints a warning when a
  label is likely to overflow its box; fix those before committing. Draw diagrams ourselves: never copy figures or
  images from the guide PDFs. To check layout, screenshot a page with headless Chrome
  (`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --screenshot=out.png file://...`).

## Content rules

- Every fact needs a source in that product's `sources` list: a public docs URL, or `(title, None)` for a public
  datasheet that is cited by title only. Check that a URL is live (look at the page `<title>`, because GitBook
  returns 200 for missing pages) before adding it. Update `CHECKED` when you recheck links.
- No pricing, no partner-only or NDA material, and no customer names other than the public references in datasheets.
- Where the public sources don't cover licensing (the Idira products), say so rather than guessing.

## Cheat sheet PDFs

- `src/cheatsheets/unit42_mdr.py` builds `assets/docs/unit42-mdr-cheatsheet.pdf` (HTML printed with headless Chrome), which
  the Unit 42 Managed Services product page links to. Re-run it after editing its content: `python3 src/cheatsheets/unit42_mdr.py`.
- The PDF must contain only public, sourced facts. An internal variant is built only with `--internal <blocks.py>`, where the
  blocks file lives outside this repo (`~/palo_guide/Study Guides/`). The script refuses a blocks file inside the repo.
  Never commit internal blocks, internal PDFs, SKUs, pricing or partner-program details here.
- `src/cheatsheets/xdr_api.py` builds `assets/docs/cortex-xdr-api-cheatsheet.pdf` (linked from the Cortex XDR page). Its
  appendix comes from `src/cheatsheets/xdr_api_catalog.json`: method, path, one-line summary, stated license and docs URL for
  each operation in the public Cortex XDR API reference. To refresh it, re-index the `xdr-api` pages of the public docs; never
  copy the corpus files themselves into the repo.

