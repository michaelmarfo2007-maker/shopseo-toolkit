"""Read-only SEO audit for a public HTML page. Python 3.10+."""
import argparse
import json
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from html.parser import HTMLParser

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.in_title = False
        self.description = ""
        self.images = 0
        self.missing_alt = 0
        self.h1 = 0
        self.canonical = ""
        self.in_json = False
        self.json_text = ""
        self.structured_data = []
        self.invalid_json = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "meta" and (a.get("name") or "").lower() == "description":
            self.description = a.get("content") or ""
        if tag == "img":
            self.images += 1
            self.missing_alt += int("alt" not in a)
        if tag == "h1":
            self.h1 += 1
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical = a.get("href") or ""
        if tag == "script" and a.get("type") == "application/ld+json":
            self.in_json = True
            self.json_text = ""

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_json:
            self.json_text += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "script" and self.in_json:
            self.in_json = False
            try:
                self.structured_data.append(json.loads(self.json_text))
            except ValueError:
                self.invalid_json += 1

    def report(self):
        warnings = []
        if not self.title.strip():
            warnings.append("Missing title")
        if not self.description.strip():
            warnings.append("Missing meta description")
        if self.missing_alt:
            warnings.append("Review images without alt attributes")
        if self.h1 != 1:
            warnings.append("Review H1 heading structure")
        if not self.canonical:
            warnings.append("No canonical link found")
        if self.invalid_json:
            warnings.append("Invalid JSON-LD detected")
        return dict(title=self.title.strip(), description=self.description,
                    images=self.images, missing_alt=self.missing_alt,
                    h1=self.h1, canonical=self.canonical,
                    json_ld_blocks=len(self.structured_data),
                    invalid_json_ld=self.invalid_json, warnings=warnings)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    args = parser.parse_args()
    parsed = urlparse(args.url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        parser.error("Provide a public HTTP(S) URL")
    try:
        with urlopen(Request(args.url, headers={"User-Agent": "ShopSEO-Toolkit/0.1"}), timeout=15) as response:
            raw = response.read(2_000_001)
            if len(raw) > 2_000_000:
                raise ValueError("Page exceeds 2 MB limit")
            audit = Audit()
            audit.feed(raw.decode(response.headers.get_content_charset() or "utf-8", errors="replace"))
            audit.close()
        print(json.dumps(audit.report(), indent=2, ensure_ascii=False))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Audit failed: {exc}\n")

if __name__ == "__main__":
    main()
