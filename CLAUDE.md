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
python3 src/build.py          # writes index.html, <area>.html, licensing.html, products/<slug>.html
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
  Related products, Sources.

## Content rules

- Every fact needs a source in that product's `sources` list: a public docs URL, or `(title, None)` for a public
  datasheet that is cited by title only. Check that a URL is live (look at the page `<title>`, because GitBook
  returns 200 for missing pages) before adding it. Update `CHECKED` when you recheck links.
- No pricing, no partner-only or NDA material, and no customer names other than the public references in datasheets.
- Where the public sources don't cover licensing (the Idira products), say so rather than guessing.
