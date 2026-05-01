#!/usr/bin/env python3
"""Fetch official Hyperliquid GitBook Markdown pages or ask page-scoped questions."""

from __future__ import annotations

import argparse
import ssl
import sys
import urllib.parse
import urllib.request


BASE = "https://hyperliquid.gitbook.io/hyperliquid-docs/"


def build_url(page: str, ask: str | None) -> str:
    if page.startswith("http://") or page.startswith("https://"):
        url = page
    else:
        url = urllib.parse.urljoin(BASE, page.lstrip("/"))
    if not url.endswith(".md") and ".md?" not in url:
        url = url.rstrip("/") + ".md"
    if ask:
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}{urllib.parse.urlencode({'ask': ask})}"
    return url


def fetch(url: str, insecure: bool) -> str:
    context = ssl._create_unverified_context() if insecure else None
    request = urllib.request.Request(url, headers={"User-Agent": "hyperliquid-api-skill/1.0"})
    with urllib.request.urlopen(request, context=context, timeout=30) as response:
        return response.read().decode("utf-8", "replace")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("page", help="Official docs page path or URL, e.g. for-developers/api/info-endpoint.md")
    parser.add_argument("--ask", help="Ask a page-scoped natural-language question via GitBook's ask query parameter")
    parser.add_argument("--insecure", action="store_true", help="Disable TLS verification for public docs lookup")
    args = parser.parse_args()

    url = build_url(args.page, args.ask)
    try:
        print(fetch(url, args.insecure))
    except Exception as exc:
        print(f"failed to fetch {url}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
