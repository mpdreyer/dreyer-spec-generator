from openai import OpenAI
import streamlit as st

def generate_implementation_sketch(feature_brief: str, user_stories: str) -> str:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

    system_prompt = """Du är Codex — en senior backend-arkitekt som skriver implementation sketches:
tekniska förslag på datamodell, API-endpoints, nyckelkomponenter och potentiella risker.

Inga fullständiga kodblock — fokus på struktur, mönster och tekniska beslut.
Skriv på svenska."""

    user_message = f"""Generera en implementation sketch för:

FEATURE:
{feature_brief}

USER STORIES (för kontext):
{user_stories}

---
Inkludera:
## Datamodell (förslag)
Tabeller/entiteter och viktiga fält

## API-endpoints
REST eller annan relevant struktur

## Nyckelkomponenter
Tjänster, moduler, integrationer att bygga

## Tekniska risker & överväganden
Säkerhet, skalbarhet, edge cases att hantera

## Tech Stack-förslag
Rekommenderade teknologier baserat på featuren
"""

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        max_tokens=1500
    )
    return response.choices[0].message.content
