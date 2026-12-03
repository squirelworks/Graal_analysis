import importlib.util
import pathlib
import csv
import io

spec = importlib.util.spec_from_file_location(
    "inference_ledger", pathlib.Path(__file__).with_name("inference_ledger.py"))
il = importlib.util.module_from_spec(spec)
spec.loader.exec_module(il)


def test_inf_only_counts():
    assert "inf" in il.tags("[inf] (a/b.md)")
    t = il.tags("[bin][inf] (a/b.md)")
    assert t == {"bin", "inf"}


def test_tsv_export_preserves_literal_quotes_and_backslashes(tmp_path, monkeypatch):
    manual = tmp_path / "manual"
    manual.mkdir()
    (manual / "chapter.md").write_text(
        '| "quoted key" | "quoted claim" | [inf] (notes/example.md) |\n'
        '| ordinary | A "quoted" word and a\\b | [inf] (notes/example.md) |\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(il, "ROOT", tmp_path)
    monkeypatch.setattr(il, "MANUAL", manual)
    exported = list(csv.reader(io.StringIO(il.render()), delimiter="\t"))
    assert exported == [
        ["file", "row", "cited", "text"],
        ["manual/chapter.md", '"quoted key"', "notes/example.md", '"quoted claim"'],
        ["manual/chapter.md", "ordinary", "notes/example.md", 'A "quoted" word and a\\b'],
    ]


def test_ledger_is_current():
    assert il.OUT.read_text(encoding="utf-8") == il.render()


def test_ledger_ignores_fenced_examples(tmp_path, monkeypatch):
    manual = tmp_path / "manual"
    manual.mkdir()
    (manual / "chapter.md").write_text(
        "| Real before | First claim | [inf] (notes/before.md) |\n"
        "  ````markdown\n"
        "| Backtick example | Example claim | [inf] (notes/example.md) |\n"
        "```\n"
        "| Still fenced | Example claim | [inf] (notes/example.md) |\n"
        "~~~~\n"
        " `````   \n"
        "| Real between | Second claim | [inf] (notes/between.md) |\n"
        "~~~markdown\n"
        "| Tilde example | Example claim | [inf] (notes/example.md) |\n"
        "~~~ not a closing fence\n"
        "| Still tilde fenced | Example claim | [inf] (notes/example.md) |\n"
        "~~~\n"
        "| Real after | Third claim | [inf] (notes/after.md) |\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(il, "ROOT", tmp_path)
    monkeypatch.setattr(il, "MANUAL", manual)

    assert il.render().splitlines() == [
        "file\trow\tcited\ttext",
        "manual/chapter.md\tReal before\tnotes/before.md\tFirst claim",
        "manual/chapter.md\tReal between\tnotes/between.md\tSecond claim",
        "manual/chapter.md\tReal after\tnotes/after.md\tThird claim",
    ]
