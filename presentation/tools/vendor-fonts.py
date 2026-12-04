#!/usr/bin/env python3
"""Download the Google Fonts used by the deck into vendor/fonts/ so the
presentation renders identically with no network access.

Run once (or after changing the font stack):  python3 tools/vendor-fonts.py
"""
import os
import re
import urllib.request

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

CSS_URL = ("https://fonts.googleapis.com/css2"
           "?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400"
           "&family=Inter:wght@400;500;600"
           "&family=JetBrains+Mono:wght@400;500"
           "&display=swap")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   os.pardir, "vendor", "fonts")


def fetch(url):
    return urllib.request.urlopen(
        urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    css = fetch(CSS_URL).decode("utf-8")

    seen = {}

    def localise(match):
        href = match.group(1)
        name = seen.get(href)
        if name is None:
            name = "font-%02d.woff2" % len(seen)
            seen[href] = name
            with open(os.path.join(OUT, name), "wb") as fh:
                fh.write(fetch(href))
        return "url(%s)" % name

    css = re.sub(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", localise, css)

    with open(os.path.join(OUT, "fonts.css"), "w", encoding="utf-8") as fh:
        fh.write(css)

    print("@font-face rules: %d, woff2 files: %d" % (css.count("@font-face"), len(seen)))


if __name__ == "__main__":
    main()
