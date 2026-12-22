from app.services.book_import import (
    Chapter,
    chapters,
    fix_glyphs,
    normalize,
    split_chapter,
)


def test_symbol_fonts_are_decoded():
    assert fix_glyphs("mm", "AdvPS3F4C13") == "μμ"
    assert fix_glyphs("D", "AdvPS44A44B") == "+"  # "CD4" is in the body font
    assert fix_glyphs("\x04", "AdvP4C4E74", {("AdvP4C4E74", "\x04"): "≥"}) == "≥"
    assert fix_glyphs("mm", "AdvOT1ef757c0") == "mm"


def test_chapters_come_from_numbered_top_level_entries():
    toc = [[1, "Cover", 1], [1, "1 - Cell Injury", 3], [2, "X", 3],
           [1, "2 - GeneticsThe contributions of Dr. Y", 9], [1, "Index", 12]]
    assert chapters(toc, 20) == [Chapter(1, "Cell Injury", 3, 8), Chapter(2, "Genetics", 9, 11)]


def test_other_books_number_their_chapters_differently():
    parts = [[1, "Preface", 1], [1, "Part I", 2], [2, "Chapter 1: Receptors", 2],
             [2, "Chapter 2: Kinetics", 5], [1, "Index", 9]]
    assert [(c.number, c.title, c.page_end, c.level) for c in chapters(parts, 10)] == [
        (1, "Receptors", 4, 2), (2, "Kinetics", 8, 2)]
    plain = [[1, "Cover", 1], [1, "Upper limb", 2], [1, "Lower limb", 6], [1, "Index", 9]]
    assert [c.title for c in chapters(plain, 10)] == ["Upper limb", "Lower limb"]


def test_chapter_is_cut_at_headings_and_review_is_skipped():
    chapter = Chapter(1, "Lung", 1, 2)
    toc = [[2, "ASTHMA", 1], [2, "SJOGREN SYNDROME", 1], [2, "RAPID REVIEW", 2]]
    lines = [(1, "ASTHMA")] + [(1, "airway text ") for _ in range(300)]
    lines += [(1, "Sjögren Syndrome")] + [(1, "dry eyes and mouth ") for _ in range(300)]
    lines += [(2, "RAPID REVIEW")] + [(2, "summary ") for _ in range(100)]
    sections = split_chapter(chapter, toc, lines)
    assert [s.title for s in sections] == ["Asthma", "Sjogren Syndrome"]
    assert all("summary" not in s.text for s in sections)


def test_different_diseases_never_share_a_section():
    chapter = Chapter(1, "Lung", 1, 1)
    toc = [[2, "INFECTIONS", 1], [3, "Lung Abscess", 1], [3, "Tuberculosis", 1],
           [4, "Epidemiology", 1]]
    lines = [(1, "INFECTIONS")] + [(1, "intro text. ")] * 40
    lines += [(1, "Lung Abscess")] + [(1, "abscess text. ")] * 60
    lines += [(1, "Tuberculosis")] + [(1, "tubercle text. ")] * 60
    lines += [(1, "Epidemiology")] + [(1, "who gets it. ")] * 60
    texts = [s.text for s in split_chapter(chapter, toc, lines)]
    assert not any("abscess" in t and "tubercle" in t for t in texts)
    assert any("tubercle" in t and "who gets it" in t for t in texts)


def test_normalize_ignores_layout():
    assert normalize("The  “Ghon” ﬁ-focus – here") == 'the "ghon" fi-focus - here'
