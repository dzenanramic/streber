"""Read a textbook once, by its table of contents, into page-traceable sections."""

import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

import pymupdf

from . import outline_free

# The book's private symbol fonts extract as ordinary letters or control codes
# ("mm" for µm, "CD4D" for CD4+). Every mapping was read off the rendered page.
_GREEK = dict(zip("abdDgklmz", "αβδΔγκλμζ", strict=True))
_PI = {"þ": "+", "¼": "=", "½": "[", "0": "′"}
FONT_FIXES: dict[str, dict[str, str]] = {
    "AdvPS3F4C13": _GREEK,
    "AdvPS3ECA66": _GREEK,
    "AdvPS4721B4": _GREEK,
    "AdvPS4BD310": _GREEK,
    "AdvPS44A44B": {"e": "–", "d": "—", "D": "+"},
    "AdvP4C4E74": _PI,
    "AdvPS3FDD77": {",": "•", "w": "~", ".": "—"},
    "AdvPSMPi4": {"8": "°"},
    "AdvPS6658": {"n": ""},  # square bullet before "RAPID REVIEW"
}
# Fonts with their own encoding: the same code means different glyphs in
# different embedded copies, so decode through each copy's glyph names.
GLYPH_NAMES = {
    "C0": "−", "C1": "·", "C2": "×", "C6": "±", "C14": "°", "C20": "≤", "C21": "≥",
    "C22": "•", "C138": "]", "thorn": "+", "onequarter": "=", "onehalf": "[", "zero": "′",
    "H9251": "α", "g3": " ", "g21": "2", "g68": "α", "g69": "β", "g71": "δ", "g72": "ε",
    "g74": "γ", "g78": "κ", "g93": "ζ",
}
ENCODED_FONTS = {"AdvP4C4E74", "AdvP4C4E46", "AdvP4C4E59", "MathematicalPi-One", "SymbolMT"}

CHAPTER = re.compile(r"^(?:chapter\s+|poglavlje\s+)?(\d+)(?:\s*[-–—.:]\s*|\s+)(\D.*)", re.IGNORECASE)
NOT_CHAPTERS = re.compile(
    r"^(front |back )?(cover|title|copyright|dedication|preface|foreword|contents|"
    r"table of contents|acknowledg|contributors|index|ifc|ibc|sadr[zž]aj|predgovor|literatura)",
    re.IGNORECASE)
SKIP_HEADINGS = {"rapid review", "suggested readings"}
MERGE_BELOW = 3000  # characters
SPLIT_ABOVE = 12000


@dataclass
class Chapter:
    number: int
    title: str
    page_start: int
    page_end: int
    level: int = 1  # depth of the chapter entry in the table of contents


@dataclass
class Section:
    chapter_no: int
    chapter_title: str
    title: str
    page_start: int
    page_end: int
    text: str
    page_offsets: list[list[int]]


def encoded_glyphs(doc, page_index: int) -> dict[tuple[str, str], str]:
    """{(font name, extracted character): real character} for one page."""
    table: dict[tuple[str, str], str] = {}
    for font in doc.get_page_fonts(page_index, full=True):
        xref, base = font[0], font[3].split("+")[-1]
        if base not in ENCODED_FONTS:
            continue
        kind, value = doc.xref_get_key(xref, "Encoding")
        if kind == "xref":
            value = doc.xref_object(int(value.split()[0]))
        differences = re.search(r"Differences\s*\[(.*?)\]", value, re.DOTALL)
        if not differences:
            continue
        code = 0
        for token in re.findall(r"\d+|/[^\s/\]]+", differences.group(1)):
            if not token.startswith("/"):
                code = int(token)
                continue
            if token[1:] in GLYPH_NAMES:
                table[(base, chr(code))] = GLYPH_NAMES[token[1:]]
            code += 1
    return table


def fix_glyphs(text: str, font: str, encoded: dict | None = None) -> str:
    static = FONT_FIXES.get(font, {})
    encoded = encoded or {}
    text = "".join(encoded.get((font, ch), static.get(ch, ch)) for ch in text)
    return "".join(ch for ch in text if ch >= " ")


def normalize(text: str) -> str:
    """Comparable form: no ligatures, case, typographic quotes/dashes or layout."""
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"[‐‑‒–—−-]", "-", text).replace("’", "'").replace("‘", "'")
    text = text.replace("“", '"').replace("”", '"').replace("\u00ad", "")
    return " ".join(text.split())


def _heading_key(text: str) -> str:
    """normalize() without accents: the TOC says "SjOgren" where the page says "Sjögren"."""
    decomposed = unicodedata.normalize("NFD", normalize(text))
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def chapters(toc: list, page_count: int) -> list[Chapter]:
    """Numbered entries, at the top level or one below (books split into parts).

    A book without numbering gets its top-level entries, minus front matter.
    """
    found: list[tuple[int, int, str, int]] = []  # toc index, number, title, level
    for level in (1, 2):
        found = [(i, int(m.group(1)), m.group(2), level)
                 for i, (depth, title, _) in enumerate(toc)
                 if depth == level and (m := CHAPTER.match(title.strip()))]
        if len(found) >= 2:
            break
    else:
        top = [(i, title) for i, (depth, title, _) in enumerate(toc)
               if depth == 1 and not NOT_CHAPTERS.match(title.strip())]
        found = [(i, n, title, 1) for n, (i, title) in enumerate(top, 1)]

    out = []
    for i, number, title, level in found:
        page = toc[i][2]
        after = next((p for depth, _, p in toc[i + 1:] if depth <= level), None)
        end = after - 1 if after else page_count
        name = title.split("The contributions")[0].strip()
        out.append(Chapter(number, name, page, max(page, end), level))
    return out


def page_lines(page, encoded: dict | None = None) -> list[str]:
    """Body lines in reading order, without running headers and footers."""
    height = page.rect.height
    lines = []
    flags = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_LIGATURES
    for block in page.get_text("dict", flags=flags)["blocks"]:
        for line in block.get("lines", []):
            _, y0, _, y1 = line["bbox"]
            if y1 < height * 0.055 or y0 > height * 0.955:
                continue
            text = "".join(fix_glyphs(s["text"], s["font"], encoded) for s in line["spans"]).strip()
            if text:
                lines.append(unicodedata.normalize("NFKC", text))
    return lines


def _find_heading(lines: list[tuple[int, str]], title: str, page: int, start: int) -> int | None:
    wanted = _heading_key(title)
    for i in range(start, len(lines)):
        line_page, text = lines[i]
        if line_page > page + 1:
            return None
        if line_page < page:
            continue
        got = _heading_key(text)
        if got == wanted or (len(got) >= 12 and wanted.startswith(got)):
            return i
        if len(wanted) >= 6 and got.startswith(wanted + "."):  # run-in heading
            return i
    return None


def _join(lines: list[tuple[int, str]]) -> tuple[str, list[list[int]]]:
    """Join lines into one string, undoing end-of-line hyphenation."""
    parts: list[str] = []
    offsets: list[list[int]] = []
    length = 0
    for page, line in lines:
        if not offsets or offsets[-1][1] != page:
            offsets.append([length, page])
        if line.endswith("-") and len(line) > 1 and line[-2].islower():
            line = line[:-1]
        else:
            line += " "
        parts.append(line)
        length += len(line)
    return "".join(parts).rstrip(), offsets


def split_chapter(chapter: Chapter, toc: list, lines: list[tuple[int, str]]) -> list[Section]:
    """Cut a chapter at its TOC headings, then size the pieces for card making."""
    entries = [(level, title.strip(), page) for level, title, page in toc
               if level > chapter.level and chapter.page_start <= page <= chapter.page_end
               and not title.startswith("bk")]  # unnamed PDF bookmarks
    marks = []  # (line index, path)
    path: dict[int, str] = {}
    cursor = 0
    for level, title, page in entries:
        path = {k: v for k, v in path.items() if k < level}
        path[level] = title
        found = _find_heading(lines, title, page, cursor)
        if found is None:
            continue  # its text stays with the previous section
        cursor = found + 1
        marks.append((found, [path[k] for k in sorted(path)]))
    if not marks or marks[0][0] > 0:
        marks.insert(0, (0, ["Uvod"]))

    pieces: list[tuple[list[str], list[tuple[int, str]]]] = []
    extra: list[list[str]] = []  # headings merged into each piece
    for n, (start, names) in enumerate(marks):
        end = marks[n + 1][0] if n + 1 < len(marks) else len(lines)
        if names[0].lower() in SKIP_HEADINGS:
            continue
        body = lines[start:end]
        if pieces:
            last_names, last_body = pieces[-1]
            small = sum(len(t) for _, t in last_body) < MERGE_BELOW
            # Only pieces of one topic are merged: never two different diseases.
            same_topic = last_names[:2] == names[:2] or (
                len(last_names) == 1 and last_names[0] == names[0])
            if small and same_topic:
                if len(last_names) == 1 and len(names) > 1:
                    # A short intro takes its first child's topic, so the next
                    # sibling does not join them.
                    pieces[-1] = (names, last_body)
                elif names[-1] != last_names[-1] and names[-1] not in extra[-1]:
                    extra[-1].append(names[-1])
                last_body.extend(body)
                continue
        pieces.append((names, list(body)))
        extra.append([])

    out = []
    for (names, body), merged in zip(pieces, extra, strict=True):
        title = " › ".join(n.title() if n.isupper() else n for n in names)
        also = [m.title() if m.isupper() else m for m in merged if m != "Clinical Features"]
        if also:
            title += "; " + ", ".join(also)
        out.extend(_sized(chapter, title, body))
    return out


def _sized(chapter: Chapter, title: str, body: list[tuple[int, str]]) -> list[Section]:
    """One piece as one section, or several if it is too long for card making."""
    chunks: list[list[tuple[int, str]]] = [[]]
    size = 0
    total = sum(len(t) for _, t in body)
    target = total / (total // SPLIT_ABOVE + 1)
    for item in body:
        if size >= target and total > SPLIT_ABOVE and chunks[-1] and chunks[-1][-1][1].endswith("."):
            chunks.append([])
            size = 0
        chunks[-1].append(item)
        size += len(item[1])
    out = []
    for i, chunk in enumerate(c for c in chunks if c):
        text, offsets = _join(chunk)
        if len(text) < 300:
            continue
        suffix = f" ({i + 1})" if len(chunks) > 1 else ""
        out.append(Section(chapter.number, chapter.title, title + suffix,
                           chunk[0][0], chunk[-1][0], text, offsets))
    return out


def split_by_headings(chapter: Chapter, lines: list[tuple[int, str]]) -> list[Section]:
    """For books without a table of contents: join short neighbouring headings."""
    pieces: list[tuple[list[str], list[tuple[int, str]]]] = []
    for names, body in outline_free.split_at_headings(lines):
        if pieces and sum(len(t) for _, t in pieces[-1][1]) < MERGE_BELOW:
            pieces[-1][0].extend(names)
            pieces[-1][1].extend(body)
        else:
            pieces.append((list(names), list(body)))
    out = []
    for names, body in pieces:
        title = "; ".join(n.capitalize() for n in names[:3]) or "Uvod"
        out.extend(_sized(chapter, title, body))
    return out


def read_book(path: Path, only_chapters: set[int] | None = None) -> tuple[list[Chapter], list[Section]]:
    with pymupdf.open(path) as doc:
        toc = doc.get_toc()
        if toc:
            found = chapters(toc, doc.page_count)
        else:
            found = [Chapter(*c) for c in outline_free.header_chapters(doc)]
        sections: list[Section] = []
        for chapter in found:
            if only_chapters is not None and chapter.number not in only_chapters:
                continue
            pages = range(chapter.page_start, chapter.page_end + 1)
            if not toc:
                lines = [(n, line) for n in pages for line in outline_free.column_lines(doc[n - 1])]
                sections.extend(split_by_headings(chapter, lines))
                continue
            lines = [(n, line) for n in pages
                     for line in page_lines(doc[n - 1], encoded_glyphs(doc, n - 1))]
            sections.extend(split_chapter(chapter, toc, lines))
    return found, sections
