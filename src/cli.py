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
    while True:
        text = input("Frage oder Text eingeben (oder 'exit' zum Beenden): ").strip()
        if text.lower() in {"exit", "quit", "beenden", "q"}:
            break
        if not text:
            continue

        treffer = find_terms(text, glossary)
        result = ask_tutor(text, treffer)

        print("\n--- Gesamturteil ---")
        print(result.verdict)
        print("\n--- Inhalt ---")
        print(result.content)
        print("\n--- Grammatik ---")
        print(result.grammar)
        print("\n--- Wortschatz ---")
        print(result.vocabulary)
        print("\n--- Nächster Schritt ---")
        print(result.next_question)



if __name__ == "__main__":
    main()