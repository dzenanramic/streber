from types import SimpleNamespace

from app.services.question_service import merge_results


def nodes(*ids):
    return [SimpleNamespace(node=SimpleNamespace(node_id=i)) for i in ids]


def test_textbook_is_not_drowned_out_by_bosnian_notes():
    merged = merge_results(nodes("book1", "book2"), nodes("n1", "n2", "n3", "n4"), 4)
    assert [n.node.node_id for n in merged] == ["book1", "book2", "n1", "n2"]


def test_no_chunk_appears_twice():
    merged = merge_results(nodes("a"), nodes("a", "b"), 4)
    assert [n.node.node_id for n in merged] == ["a", "b"]
