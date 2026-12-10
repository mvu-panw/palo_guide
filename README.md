# PANW Portfolio Guide

An unofficial, plain-language study guide to the Palo Alto Networks portfolio: Network Security (Strata), SASE,
AI Security, Cloud Security, Security Operations (Cortex), Identity Security (Idira) and Unit 42.

Every product page answers the same four questions:

1. **What it does**: a summary and key capabilities.
2. **The analogy**: a simple comparison that makes it stick.
3. **Design and sizing**: what to ask and measure before proposing it.
4. **How it's licensed**: the license model, tiers, bundles and gotchas.

The [licensing page](licensing.html) compares the licensing patterns across the whole portfolio.

## Build

The HTML is generated from Python content modules and committed as-is, so GitHub Pages needs no build step.

```bash
python3 src/build.py            # regenerate index.html, the area pages, licensing.html, reference-architectures.html and products/*.html
python3 src/cheatsheets/unit42_mdr.py   # regenerate assets/docs/unit42-mdr-cheatsheet.pdf (public facts only)
python3 src/cheatsheets/xdr_api.py       # regenerate assets/docs/cortex-xdr-api-cheatsheet.pdf (Cortex XDR API + integrations)
python3 -m http.server 8080     # preview at http://localhost:8080
```

Edit `src/content/*.py`, not the generated HTML.

## Sources

Diagrams are simplified logical drawings made for this site from the public reference-architecture guides.

Content is summarized from public docs.paloaltonetworks.com and cortex-docs.paloaltonetworks.com pages and from public
datasheets, checked December 8, 2026. This is not an official Palo Alto Networks publication and is not a quote.
Confirm features, SKUs and pricing against the official documentation and price list.
