#!/usr/bin/env python3
"""Bundle presentation.html into ONE self-contained file: dist/how-i-make-presentations.html.

Inlines every stylesheet, script, font, image and the video as data: URIs, so the
file can be emailed or copied to another machine and opened by double-clicking.
No network, no folders to keep together.

  npm run bundle      (builds first)

Font Awesome's .ttf fallbacks are dropped (every current browser uses the woff2),
which keeps the file a few MB smaller.
"""
import base64
import mimetypes
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir))
SRC = os.path.join(ROOT, "presentation.html")
OUT = os.path.join(ROOT, "dist", "how-i-make-presentations.html")

mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("video/mp4", ".mp4")


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as fh:
        return f"data:{mime};base64,{base64.b64encode(fh.read()).decode()}"


def is_local(ref):
    return not re.match(r"^(data:|https?:|#)", ref)


def inline_css(path):
    css = open(path, encoding="utf-8").read()
    base = os.path.dirname(path)
    # drop truetype fallbacks: ", url(x.ttf) format("truetype")"
    css = re.sub(r',\s*url\([^)]*\.ttf\)\s*format\(["\']truetype["\']\)', "", css)

    def repl(m):
        ref = m.group(1).strip("'\"")
        if not is_local(ref):
            return m.group(0)
        target = os.path.normpath(os.path.join(base, ref.split("?")[0].split("#")[0]))
        if not os.path.exists(target):
            # e.g. Font Awesome's v4-compatibility font, which the deck never vendored or used
            print(f"  skipped missing {os.path.relpath(target, ROOT)}")
            return "url(data:,)"
        return f"url({data_uri(target)})"

    return re.sub(r"url\(([^)]+)\)", repl, css)


html = open(SRC, encoding="utf-8").read()

# src= / poster= on img, video, source tags only (done before the JS is inlined: reveal.js contains <img src="${...}"> templates)
def inline_media(tag):
    return re.sub(
        r'\b(src|poster)="([^"]+)"',
        lambda m: f'{m.group(1)}="{data_uri(os.path.join(ROOT, m.group(2)))}"' if is_local(m.group(2)) else m.group(0),
        tag.group(0))


MEDIA_TAG = r"<(?:img|video|source)\b[^>]*>"
html = re.sub(MEDIA_TAG, inline_media, html)


def check(pattern, what):
    left = [t for t in re.findall(pattern, html) if re.search(r'(?:href|src|poster)="(?!data:|https?:|#)', t)]
    if left:
        raise SystemExit(f"Unbundled {what} remain: {[t[:80] for t in left[:5]]}")


check(MEDIA_TAG, "media references")

# <link rel="stylesheet" href="..."> -> <style>
html = re.sub(
    r'<link rel="stylesheet" href="([^"]+)">',
    lambda m: "<style>\n" + inline_css(os.path.join(ROOT, m.group(1))) + "\n</style>",
    html)
check(r"<link\b[^>]*>", "stylesheet links")

# <script src="..."></script> -> inline (guard against a literal </script> inside)
html = re.sub(
    r'<script src="([^"]+)"></script>',
    lambda m: "<script>\n" + open(os.path.join(ROOT, m.group(1)), encoding="utf-8").read()
    .replace("</script", "<\\/script") + "\n</script>",
    html)
if re.search(r'<script src="(?!https?:)', html.split("<script>")[0]):
    raise SystemExit("Unbundled script tags remain")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(html)
print(f"wrote {os.path.relpath(OUT, ROOT)}  ({os.path.getsize(OUT) / 1e6:.1f} MB)")
