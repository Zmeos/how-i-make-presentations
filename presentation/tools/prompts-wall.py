#!/usr/bin/env python3
"""making-of/prompts.md -> making-of/prompts-wall.html

Pulls every prompt (the "> " quoted lines under each "## N · date" heading)
out of the log, verbatim, and writes an HTML fragment that the "every prompt"
slide inlines with <!-- INCLUDE making-of/prompts-wall.html -->.

Run after editing the log:  npm run prompts
"""
import html
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)
SRC = os.path.join(ROOT, "making-of", "prompts.md")
OUT = os.path.join(ROOT, "making-of", "prompts-wall.html")


def main():
    text = open(SRC, encoding="utf-8").read()
    entries = re.split(r"^## ", text, flags=re.M)[1:]
    blocks = []
    for entry in entries:
        head, _, body = entry.partition("\n")
        num = head.split("·")[0].strip()
        lines = [l[2:] if l.startswith("> ") else l[1:] for l in body.splitlines() if l.startswith(">")]
        prompt = "\n".join(lines).strip("\n")
        paras = [p for p in re.split(r"\n\s*\n", prompt) if p.strip()]
        inner = "".join(
            "<p>%s</p>" % html.escape(p).replace("\n", "<br>") for p in paras
        )
        blocks.append(
            '<div class="prompt"><p class="prompt__num">%s</p>%s</div>' % (num, inner)
        )
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write('<div class="prompt-wall">\n' + "\n".join(blocks) + "\n</div>\n")
    print("%d prompts -> %s" % (len(blocks), os.path.relpath(OUT, ROOT)))


if __name__ == "__main__":
    main()
