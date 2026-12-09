"""Static site check: every local href/src points at a file that exists, and every #anchor exists."""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)
            if name in ("href", "src", "poster") and value:
                self.refs.append(value)
            if name == "srcset" and value:
                self.refs.extend(part.strip().split(" ")[0] for part in value.split(","))


def main() -> int:
    problems = []
    pages = sorted(ROOT.glob("*.html"))
    parsed = {}
    for page in pages:
        c = Collector()
        c.feed(page.read_text(encoding="utf-8"))
        parsed[page.name] = c
    for name, c in parsed.items():
        for ref in c.refs:
            u = urlparse(ref)
            if u.scheme or ref.startswith("//"):
                if ref.startswith("//"):
                    problems.append(f"{name}: protocol-relative URL {ref}")
                continue
            target = u.path
            if not target:
                if u.fragment and u.fragment not in c.ids:
                    problems.append(f"{name}: missing anchor #{u.fragment}")
                continue
            path = (ROOT / target).resolve()
            if path.is_dir():
                path = path / "index.html"
            if not path.exists():
                problems.append(f"{name}: missing file {ref}")
            elif u.fragment and path.name in parsed and u.fragment not in parsed[path.name].ids:
                problems.append(f"{name}: missing anchor {ref}")
    for p in problems:
        print(p)
    print(f"checked {len(pages)} pages, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
