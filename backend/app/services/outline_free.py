"""Chapters and sections for a two-column PDF that has no bookmarks.

Chapters come from the running header ("Poglavlje 6 Kontrakcija ..."), sections
from the all-capitals headings in the body. Written for the Bosnian translation
of Guyton and Hall; figure captions, figure labels and tables are left out
(they are set in smaller type and would interleave with the body).
"""

import collections
import re
import unicodedata

HEADER = re.compile(r"^poglavlje (\d[\d ]*?)\.? +(\D.*)", re.IGNORECASE)
CAPTION = re.compile(r"^(slika|tabela|tablica) \d", re.IGNORECASE)
END_OF_CHAPTER = re.compile(r"^(bibliografija|literatura)$", re.IGNORECASE)
TOP, BOTTOM = 0.055, 0.955
HEADER_BAND = 0.13  # some running headers sit lower than the body cut-off
# The opening page of a chapter has no header and the first one follows two pages later.
PAGES_BEFORE_FIRST_HEADER = 2
# The translation shrank the type to fit, so body text is 6.8 to 9 pt depending on the page.
MIN_BODY_SIZE, MAX_BODY_SIZE = 6.5, 12.0
LABEL_CHARS = 40  # a shorter block in another size is a figure label
COLUMN_SPLIT = 0.45  # of the page width


def _blocks(page):
    """[[(bbox, size, text), ...]], one list per paragraph or label."""
    for block in page.get_text("dict")["blocks"]:
        lines = []
        for line in block.get("lines", []):
            text = "".join(span["text"] for span in line["spans"])
            text = " ".join(unicodedata.normalize("NFKC", text).split())
            text = "".join(ch for ch in text if ch >= " ")  # Postgres rejects NUL
            if text:
                lines.append((line["bbox"], max(span["size"] for span in line["spans"]), text))
        if lines:
            yield lines


def header_chapters(doc) -> list[tuple[int, str, int, int]]:
    """[(number, title, first page, last page)] read from the running headers."""
    first: dict[int, int] = {}
    titles: dict[int, collections.Counter] = collections.defaultdict(collections.Counter)
    for i, page in enumerate(doc):
        for bbox, _, text in (line for block in _blocks(page) for line in block):
            if (bbox[1] < page.rect.height * HEADER_BAND and (m := HEADER.match(text))
                    and m.group(2)[0].isupper()):
                number = int(m.group(1).replace(" ", ""))
                first.setdefault(number, i + 1)
                titles[number][m.group(2)] += 1
    starts = sorted((max(1, page - PAGES_BEFORE_FIRST_HEADER), n) for n, page in first.items())
    return [(n, titles[n].most_common(1)[0][0], start,
             starts[i + 1][0] - 1 if i + 1 < len(starts) else doc.page_count)
            for i, (start, n) in enumerate(starts)]


def is_heading(text: str) -> bool:
    return text.isupper() and bool(re.search(r"[^\W\d_]{4}", text))


def column_lines(page) -> list[str]:
    """Body lines: the left column top to bottom, then the right one."""
    height = page.rect.height
    blocks = [[line for line in block
               if line[0][3] >= height * TOP and line[0][1] <= height * BOTTOM]
              for block in _blocks(page)]
    sizes: collections.Counter = collections.Counter()
    for block in blocks:
        for _, size, text in block:
            if size >= MIN_BODY_SIZE:
                sizes[round(size, 1)] += len(text)
    if not sizes:
        return []
    body = sizes.most_common(1)[0][0]
    kept = []
    for block in blocks:
        if not block or CAPTION.match(block[0][2]):
            continue
        label = sum(len(text) for *_, text in block) < LABEL_CHARS
        for bbox, size, text in block:
            if not body - 0.4 <= size <= MAX_BODY_SIZE:
                continue
            if bbox[1] < height * HEADER_BAND and HEADER.match(text):
                continue
            if (label and abs(size - body) > 0.1 and not is_heading(text)
                    and not END_OF_CHAPTER.match(text)):
                continue
            kept.append((bbox[0] > page.rect.width * COLUMN_SPLIT, bbox[1], bbox[0], text))
    return [item[-1] for item in sorted(kept)]


def split_at_headings(lines: list[tuple[int, str]]) -> list[tuple[list[str], list[tuple[int, str]]]]:
    """[(headings, body)]; stops at the bibliography."""
    pieces: list[tuple[list[str], list[tuple[int, str]]]] = [([], [])]
    heading_open = False
    for page, text in lines:
        if END_OF_CHAPTER.match(text):
            break
        if is_heading(text):
            if heading_open:  # a heading wrapped over two lines
                pieces[-1][0][-1] += " " + text
            else:
                pieces.append(([text], []))
        pieces[-1][1].append((page, text))
        heading_open = is_heading(text)
    return [p for p in pieces if p[1]]
