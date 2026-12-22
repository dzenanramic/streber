import pymupdf

from app.services import outline_free
from app.services.book_import import read_book
from app.services.subject_service import SubjectService

BODY = "Ovo je recenica iz tijela poglavlja o kontrakciji misica."


def _book(path):
    doc = pymupdf.open()
    for n in range(1, 9):
        page = doc.new_page(width=612, height=782)
        if n in (3, 7):
            number = 1 if n == 3 else 2
            page.insert_text((300, 25), f"Poglavlje {number} Naslov {number}", fontsize=8)
        # Right column is written first: reading order must not follow the file.
        page.insert_text((320, 100), f"desno {n}. {BODY}", fontsize=8)
        page.insert_text((54, 100), "PRVI NASLOV" if n == 1 else f"lijevo {n}. {BODY}", fontsize=8)
        for i in range(8):
            page.insert_text((54, 120 + 12 * i), BODY, fontsize=8)
        page.insert_text((54, 600), "sitni potpis slike", fontsize=6)
    doc.save(path)


def test_chapters_and_columns_without_bookmarks(tmp_path):
    book = tmp_path / "book.pdf"
    _book(book)
    chapters, sections = read_book(book)

    assert [(c.number, c.title, c.page_start, c.page_end) for c in chapters] == [
        (1, "Naslov 1", 1, 4), (2, "Naslov 2", 5, 8)]
    text = sections[0].text
    assert sections[0].title.startswith("Prvi naslov")
    assert text.index("lijevo 2.") < text.index("desno 2.")
    assert "sitni potpis" not in text


def test_bibliography_ends_the_chapter():
    lines = [(1, "UVOD U TEMU"), (1, "tekst"), (2, "Bibliografija"), (2, "Autor A. 2020.")]
    assert outline_free.split_at_headings(lines) == [
        (["UVOD U TEMU"], [(1, "UVOD U TEMU"), (1, "tekst")])]


def test_imported_textbook_counts_as_subject_books(tmp_path):
    (tmp_path / "fiziologija").mkdir()
    status = SubjectService(tmp_path).status(
        "fiziologija", card_counts={"fiziologija": 1}, textbooks={"fiziologija"})
    assert status["has_books"] and status["ready"]
