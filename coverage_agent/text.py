"""Turn CMS HTML into plain text, and check that quotes really appear in a source."""

import html
import re
from dataclasses import dataclass
from html.parser import HTMLParser

from .errors import ToolError

BLOCKS = {"p", "div", "br", "ul", "ol", "li", "tr", "table", "h1", "h2", "h3", "h4", "h5", "h6"}


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in BLOCKS:
            self.out.append("\n")
        if tag == "li":
            self.out.append("- ")
        if tag in ("td", "th"):
            self.out.append(" | ")

    def handle_endtag(self, tag):
        if tag in BLOCKS:
            self.out.append("\n")

    def handle_data(self, data):
        self.out.append(re.sub(r"\s+", " ", data))


def html_to_text(raw: str) -> str:
    """CMS escapes its HTML before putting it in JSON, so unescape once, then strip the tags."""
    if "<" not in raw:
        raw = html.unescape(raw)
    parser = _Text()
    parser.feed(raw)
    parser.close()
    lines = (re.sub(r"\s+", " ", line).strip() for line in "".join(parser.out).split("\n"))
    return "\n".join(line for line in lines if line and line != "-")


# Characters that look the same to a reader. Folding them avoids rejecting an honest quote.
FOLD = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                      "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "-", "\u2014": "-",
                      "\u00a0": " ", "\u202f": " ", "\u2009": " "})


def _normalize(text: str) -> tuple[str, list[int]]:
    """Fold look-alike characters and runs of whitespace. Also map back to original positions."""
    out, positions = [], []
    for i, char in enumerate(text.translate(FOLD)):
        if char.isspace():
            if out and out[-1] == " ":
                continue
            char = " "
        out.append(char)
        positions.append(i)
    return "".join(out), positions


@dataclass(frozen=True)
class Span:
    start: int
    end: int


def find_quote(quote: str, source: str, source_name: str, min_words: int = 1) -> Span:
    """Locate a quote in its source, or explain why it was rejected.

    Wording, capitals and punctuation must match exactly. Only whitespace and look-alike
    characters are forgiven, so a paraphrase can never pass as a quote.
    """
    wanted = _normalize(quote)[0].strip()
    if len(wanted.split()) < min_words or len(wanted) < 2:
        raise ToolError(f"Quote is too short. Copy at least {min_words} consecutive words from {source_name}.")
    haystack, positions = _normalize(source)
    start = haystack.find(wanted)
    if start >= 0:
        return Span(positions[start], positions[start + len(wanted) - 1] + 1)

    if "..." in wanted or "\u2026" in wanted:
        raise ToolError(f"Quote contains an ellipsis and is not in {source_name}. Use one unbroken passage per quote.")
    words, matched = wanted.split(" "), 0
    while matched < len(words) and " ".join(words[: matched + 1]) in haystack:
        matched += 1
    hint = f'It matches up to: "{" ".join(words[:matched])}".' if matched else "No part of its opening matches."
    raise ToolError(f"Quote is not in {source_name}. {hint} Copy the text exactly, without paraphrasing.")
