import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()


class TutorResponse(BaseModel):
    inhalt: str
    grammatik_korrektur: str
    vokabeln: list[str]


def load_system_prompt(path: str = "prompts/system_tutor.md") -> str:
    return Path(path).read_text(encoding="utf-8")


def ask_tutor(question: str, glossary_hits: list[dict]) -> TutorResponse:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY fehlt in der .env-Datei.")

    client = genai.Client(api_key=api_key)
    system_instruction = load_system_prompt()
    context_text = "\n".join(
        f"- {item['term']} ({item['en']}): {item['definition']}"
        for item in glossary_hits
    ) or "Keine direkten Glossar-Treffer."

    prompt = (
        f"Glossar-Kontext:\n{context_text}\n\n"
        f"Nutzerfrage / Text:\n{question}"
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "system_instruction": system_instruction,
            "response_mime_type": "application/json",
            "response_schema": TutorResponse,
        },
    )
    return TutorResponse.model_validate_json(response.text)