from pydantic import BaseModel, Field


class TutorFeedback(BaseModel):
    verdict: str = Field(
        description="Kurzes Gesamturteil in 1 Satz (Bestanden / Teilweise korrekt / Überarbeiten)."
    )
    content: str = Field(
        description="Fachliche Bewertung: Befund, Denkfehler und Korrektur."
    )
    grammar: str = Field(
        description="Grammatik- und Rechtschreibkorrekturen mit Kurzgrund, oder 'Keine relevanten Fehler.'"
    )
    vocabulary: str = Field(
        description="Wortschatz-Check mit Glossar-Abgleich und 1-2 präziseren Fachbegriffen."
    )
    next_question: str = Field(
        description="Genau eine gezielte Kontrollfrage oder Mini-Aufgabe als nächster Schritt."
    )