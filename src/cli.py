import json
from pathlib import Path
from src.tutor import ask_tutor


def load_glossary(path: str = "data/glossary/terms.json") -> list[dict]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def find_terms(text: str, glossary: list[dict]) -> list[dict]:
    q = text.lower()
    return [e for e in glossary if e["term"].lower() in q or e["en"].lower() in q]


def main() -> None:
    glossary = load_glossary()
    text = input("Frage oder Text eingeben: ").strip()
    treffer = find_terms(text, glossary)

    result = ask_tutor(text, treffer)
    print("\n--- Inhalt ---")
    print(result.inhalt)
    print("\n--- Grammatik ---")
    print(result.grammatik_korrektur)
    print("\n--- Wortschatz ---")
    for v in result.vokabeln:
        print(f"- {v}")


if __name__ == "__main__":
    main()