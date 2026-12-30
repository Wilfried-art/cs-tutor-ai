import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.schemas import TutorFeedback

load_dotenv()


def load_system_prompt(path: str = "prompts/system_tutor.md") -> str:
    return Path(path).read_text(encoding="utf-8")


def ask_tutor(question: str, glossary_hits: list[dict]) -> TutorFeedback:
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
            "response_schema": TutorFeedback,
        },
    )
    if response.parsed is not None:
        return response.parsed
    if not response.text:
        raise RuntimeError("Leere Antwort von Gemini erhalten.")
    return TutorFeedback.model_validate_json(response.text)


def evaluate_answer(client, model: str, system_prompt: str, user_message: str) -> TutorFeedback:
    response = client.models.generate_content(
        model=model,
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            response_mime_type="application/json",
            response_schema=TutorFeedback,
        ),
    )
    if response.parsed is not None:
        return response.parsed
    if not response.text:
        raise RuntimeError("Leere Antwort von Gemini erhalten.")
    return TutorFeedback.model_validate_json(response.text)