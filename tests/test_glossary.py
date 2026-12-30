import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.cli import find_terms, load_glossary


def test_real_glossary_is_utf8_without_bom():
    glossary_path = ROOT / "data" / "glossary" / "terms.json"
    raw = glossary_path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), "terms.json darf keine UTF-8-BOM enthalten"

    data = json.loads(raw.decode("utf-8"))
    assert isinstance(data, (list, dict))


def test_load_glossary_from_temp_file(tmp_path: Path):
    sample = tmp_path / "terms.json"
    payload = [
        {"de": "Rekursion", "en": "recursion"},
        {"de": "Komplexität", "en": "complexity"},
    ]
    sample.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    loaded = load_glossary(sample)
    assert len(loaded) == 2


def test_find_terms_matches_term_and_en():
    terms = [
        {"term": "Rekursion", "en": "recursion"},
        {"term": "Komplexität", "en": "complexity"},
    ]
    matches = find_terms("Was ist Rekursion und complexity?", terms)
    matched_terms = {item.get("term") for item in matches}
    assert "Rekursion" in matched_terms
    assert "Komplexität" in matched_terms