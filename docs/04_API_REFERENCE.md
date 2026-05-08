# API-referens -- Koddokumentation

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## generators/claude_generator.py

### generate_user_stories

```python
def generate_user_stories(feature_brief: str) -> str
```

Genererar user stories med Claude Sonnet 4.5 via Anthropic API.

**Parametrar:**
| Parameter | Typ | Beskrivning |
|---|---|---|
| feature_brief | str | Fritextbeskrivning av featuren |

**Returvarde:**
- `str` -- Markdown-formaterade user stories (US-01, US-02, ...)

**Exceptions:**
- `anthropic.AuthenticationError` -- Ogiltig API-nyckel
- `anthropic.RateLimitError` -- For manga anrop
- `anthropic.APIConnectionError` -- Natverksfel
- `anthropic.APIStatusError` -- Ovriga API-fel

**Anvandning:**
```python
from generators.claude_generator import generate_user_stories
stories = generate_user_stories("Vi behover ett BankID-inloggningssystem...")
```

---

## generators/gemini_generator.py

### generate_acceptance_criteria

```python
def generate_acceptance_criteria(feature_brief: str, user_stories: str) -> str
```

Genererar acceptance criteria och testfall med Gemini 2.5 Flash via Google Generative AI.

**Parametrar:**
| Parameter | Typ | Beskrivning |
|---|---|---|
| feature_brief | str | Fritextbeskrivning av featuren |
| user_stories | str | User stories fran Architetto (anvands som kontext) |

**Returvarde:**
- `str` -- Markdown med acceptance criteria (Given/When/Then) och testfall

**Exceptions:**
- `google.api_core.exceptions.InvalidArgument` -- Ogiltig API-nyckel
- `google.api_core.exceptions.ResourceExhausted` -- Rate limit
- `Exception` -- Ovriga fel fran Google API

**API-nyckellogik:**
Funktionen provar forst `GEMINI_API_KEY`, sedan `GOOGLE_API_KEY` fran Streamlit secrets. Detta matchar konventionen fran Dreyer AI Studio.

**Anvandning:**
```python
from generators.gemini_generator import generate_acceptance_criteria
criteria = generate_acceptance_criteria("Feature brief...", "US-01: ...")
```

---

## generators/codex_generator.py

### generate_implementation_sketch

```python
def generate_implementation_sketch(feature_brief: str, user_stories: str) -> str
```

Genererar en teknisk implementation sketch med GPT-4o via OpenAI API.

**Parametrar:**
| Parameter | Typ | Beskrivning |
|---|---|---|
| feature_brief | str | Fritextbeskrivning av featuren |
| user_stories | str | User stories fran Architetto (anvands som kontext) |

**Returvarde:**
- `str` -- Markdown med datamodell, API-endpoints, komponenter, risker och tech stack

**Exceptions:**
- `openai.AuthenticationError` -- Ogiltig API-nyckel
- `openai.RateLimitError` -- For manga anrop
- `openai.APIConnectionError` -- Natverksfel

**Anvandning:**
```python
from generators.codex_generator import generate_implementation_sketch
sketch = generate_implementation_sketch("Feature brief...", "US-01: ...")
```

---

## supabase_client.py

### get_client

```python
def get_client() -> Client
```

Skapar och returnerar en Supabase-klient med credentials fran Streamlit secrets.

**Returvarde:**
- `supabase.Client` -- Konfigurerad Supabase-klient

### push_to_ai_studio

```python
def push_to_ai_studio(
    project_name: str,
    feature_brief: str,
    assigned_agent: str,
    stories: str | None,
    criteria: str | None,
    sketch: str | None
) -> dict
```

Skapar ett fullstandigt projekt i Supabase med tasks, deliverables och chat-logg.

**Parametrar:**
| Parameter | Typ | Beskrivning |
|---|---|---|
| project_name | str | Namn pa projektet |
| feature_brief | str | Fullstandig feature-beskrivning |
| assigned_agent | str | Agentnamn fran dropdown (t.ex. "Architetto") |
| stories | str eller None | User stories fran Claude |
| criteria | str eller None | Acceptance criteria fran Gemini |
| sketch | str eller None | Implementation sketch fran GPT-4o |

**Returvarde:**
- `dict` -- `{"project_id": str, "project_name": str}`

**Vad som skapas i Supabase:**
1. En rad i `projects` med metadata och tech stack
2. En rad i `tasks` (om stories finns) med status "todo"
3. 1-3 rader i `deliverables` (en per tillganglig output)
4. 2 rader i `chat_messages` (anvandar-input + systemsammanfattning)

**Exceptions:**
- `postgrest.exceptions.APIError` -- Supabase API-fel (t.ex. saknad tabell, constraint violation)
- `Exception` -- Natverksfel eller konfigurationsfel

**Anvandning:**
```python
from supabase_client import push_to_ai_studio
result = push_to_ai_studio(
    project_name="BankID Login",
    feature_brief="Vi behover...",
    assigned_agent="Architetto",
    stories="## User Stories\n...",
    criteria="## Acceptance Criteria\n...",
    sketch="## Datamodell\n..."
)
print(result["project_id"])
```
