#!/usr/bin/env python3
"""Validate the structure and feed URLs in an OPML subscription list."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse


def fail(message: str) -> None:
    print(f"FEIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate(path: Path) -> None:
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError) as error:
        fail(f"kan ikke lese gyldig XML fra {path}: {error}")

    if root.tag != "opml":
        fail(f"rot-elementet må være 'opml', ikke {root.tag!r}")
    if not root.get("version"):
        fail("OPML-elementet mangler versjon")

    title = root.findtext("./head/title")
    if not title or not title.strip():
        fail("dokumentet mangler tittel i head/title")

    body = root.find("./body")
    if body is None:
        fail("dokumentet mangler body")

    groups = body.findall("./outline")
    if not groups:
        fail("dokumentet inneholder ingen toppnivåmapper")

    feeds = [
        outline
        for outline in body.iter("outline")
        if outline.get("type", "").lower() in {"rss", "atom"}
        or outline.get("xmlUrl")
    ]
    if not feeds:
        fail("dokumentet inneholder ingen abonnementer")

    urls: set[str] = set()
    for number, feed in enumerate(feeds, start=1):
        name = feed.get("title") or feed.get("text")
        if not name or not name.strip():
            fail(f"abonnement {number} mangler navn")

        url = feed.get("xmlUrl")
        if not url:
            fail(f"{name!r} mangler xmlUrl")

        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            fail(f"{name!r} har ugyldig feed-adresse: {url}")
        if url in urls:
            fail(f"duplikat feed-adresse: {url}")
        urls.add(url)

    print(f"OK: {len(feeds)} abonnementer i {len(groups)} toppnivåmapper")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="OPML-filen som skal valideres")
    args = parser.parse_args()
    validate(args.path)


if __name__ == "__main__":
    main()
