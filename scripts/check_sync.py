#!/usr/bin/env python3
"""Check that index.html and profile.md state the same facts.

Run from the repo root before publishing: python3 scripts/check_sync.py
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCKS = {"h1", "h2", "h3", "h4", "p", "li"}


class Page(HTMLParser):
    """Collects text blocks, metadata lines and tags inside #human-view."""

    def __init__(self):
        super().__init__()
        self.active = False
        self.current = None
        self.items = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id") == "human-view":
            self.active = True
        if self.active and (tag in BLOCKS or attrs.get("class") in ("meta", "tag")):
            self.current = (tag, [])

    def handle_data(self, data):
        if self.current:
            self.current[1].append(data)

    def handle_endtag(self, tag):
        if tag == "main":
            self.active = False
        if self.current and tag == self.current[0]:
            self.items.append(" ".join("".join(self.current[1]).split()))
            self.current = None


page = Page()
page.feed((ROOT / "index.html").read_text(encoding="utf-8"))

facts = []
for line in (ROOT / "profile.md").read_text(encoding="utf-8").splitlines():
    line = re.sub(r"^(#+|-) ", "", line.strip())
    if not line or re.match(r"(LinkedIn|GitHub|Website|Source): https://", line):
        continue
    label, _, rest = line.partition(": ")
    if label == "Technologies":
        facts += rest.split(", ")
    elif rest and label in page.items:
        facts += [label] + rest.split(", ")
    else:
        facts.append(line.rstrip(":"))

only_page = sorted(set(page.items) - set(facts))
only_md = sorted(set(facts) - set(page.items))
for name, items in (("index.html", only_page), ("profile.md", only_md)):
    for item in items:
        print(f"Only in {name}: {item}")
if only_page or only_md or not page.items:
    sys.exit(1)
print(f"In sync: {len(set(facts))} facts match.")
