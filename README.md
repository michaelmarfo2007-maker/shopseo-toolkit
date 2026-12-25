# ShopSEO Toolkit

Free, dependency-free SEO audits for public Shopify and other HTML pages.

## Quick start
Requires Python 3.10+.

```sh
git clone https://github.com/michaelmarfo2007-maker/shopseo-toolkit.git
cd shopseo-toolkit
python shopseo.py https://example.com
```

Checks page titles, meta descriptions, missing image alt attributes, H1 headings, canonical links and JSON-LD syntax. Outputs JSON. No API keys required.

## Tests
`python -m unittest discover -s tests`

## Limitations
Static HTML only; no JavaScript rendering, complete schema validation or broken-link checking. Respect website policies and audit authorized pages only.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports and genuine contributions are welcome.
