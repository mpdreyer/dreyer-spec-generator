# ⚡ Dreyer Spec Generator

> AI-Assisted Spec Generator — Claude + Gemini + GPT-4o → Dreyer AI Studio

Tar en fritext feature-beskrivning och genererar tre parallella outputs som sedan pushas till Dreyer AI Studio för vidare bearbetning av en 12-agent multi-model architecture.

## Vad det gör

| Agent | Modell | Output |
|---|---|---|
| Architetto | Claude Sonnet 4.5 | User Stories (Som / vill jag / så att) |
| Logica | Gemini 2.5 Flash | Acceptance Criteria (Given/When/Then) + Testfall |
| Codex | GPT-4o | Implementation Sketch (datamodell, endpoints, risker) |

Resultatet pushas direkt till **Dreyer AI Studio** via Supabase — synligt som projekt med tasks och deliverables, redo att tas över av AI Studios egna agenter.

## Stack

- Streamlit (UI)
- Anthropic API (Claude)
- Google Generative AI (Gemini)
- OpenAI API (GPT-4o)
- Supabase (delad backend med Dreyer AI Studio)

## Setup

1. Kopiera `.streamlit/secrets.toml` med dina API-nycklar (se `.streamlit/secrets.toml.example` om tillgänglig)
2. `pip install -r requirements.txt`
3. `streamlit run app.py`

## Krävda secrets

- `ANTHROPIC_API_KEY`
- `GEMINI_API_KEY` (eller `GOOGLE_API_KEY`)
- `OPENAI_API_KEY`
- `SUPABASE_URL`
- `SUPABASE_KEY`

## Arkitektur
