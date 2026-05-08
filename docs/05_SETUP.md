# Installation och konfiguration

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## Forutsattningar

- Python 3.11 eller hogre
- pip (Python-pakethanterare)
- Tillgang till foljande API:er:
  - Anthropic (Claude)
  - Google Generative AI (Gemini)
  - OpenAI (GPT-4o)
  - Supabase

## Steg-for-steg setup

### 1. Klona eller kopiera projektet

```bash
cd /path/to/projects
git clone <repo-url> dreyer-spec-generator
cd dreyer-spec-generator
```

### 2. Installera beroenden

```bash
pip install -r requirements.txt
```

Foljande paket installeras:
- streamlit >= 1.35.0
- anthropic >= 0.25.0
- openai >= 1.30.0
- google-generativeai >= 0.7.0
- supabase >= 2.4.0

### 3. Konfigurera secrets

Skapa filen `.streamlit/secrets.toml` med dina API-nycklar:

```toml
SUPABASE_URL = "https://xxxxxxxxxx.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIs..."
ANTHROPIC_API_KEY = "sk-ant-..."
OPENAI_API_KEY = "sk-..."
GEMINI_API_KEY = "AIzaSy..."
GOOGLE_API_KEY = "AIzaSy..."
```

Viktigt: Denna fil ar listad i `.gitignore` och ska aldrig committas.

### 4. Starta appen

```bash
streamlit run app.py
```

Appen oppnas pa `http://localhost:8501`.

## Var hamtar man API-nycklar?

### Anthropic (ANTHROPIC_API_KEY)
1. Ga till https://console.anthropic.com/
2. Navigera till API Keys
3. Skapa en ny nyckel
4. Kopiera nyckeln (borjar med `sk-ant-`)

### Google / Gemini (GEMINI_API_KEY / GOOGLE_API_KEY)
1. Ga till https://aistudio.google.com/apikey
2. Skapa en ny API-nyckel
3. Kopiera nyckeln (borjar med `AIzaSy`)

### OpenAI (OPENAI_API_KEY)
1. Ga till https://platform.openai.com/api-keys
2. Skapa en ny nyckel
3. Kopiera nyckeln (borjar med `sk-`)

### Supabase (SUPABASE_URL och SUPABASE_KEY)
1. Ga till https://supabase.com/dashboard
2. Valj projektet (eller skapa ett nytt)
3. Navigera till Settings > API
4. Kopiera Project URL och anon/public key

## Supabase-projektet

Dreyer Spec Generator delar Supabase-backend med Dreyer AI Studio.

- **Projekt-ID**: jpeijjnpkayzrgdefjxi
- **Region**: Standard (EU)
- **Tabeller som anvands**: projects, tasks, deliverables, chat_messages

Dessa tabeller maste redan finnas i Supabase-projektet. De skapas normalt via Dreyer AI Studios migreringar.

## Koppling till Dreyer AI Studio

Spec Generator och AI Studio delar samma Supabase-projekt. Det innebar att:

- Projekt skapade via Spec Generator syns direkt i AI Studio
- AI Studio-agenterna kan lasa och bearbeta deliverables
- Chat-historik ar delad mellan bada apparna

For att koppla ihop dem behovs bara samma SUPABASE_URL och SUPABASE_KEY i bada apparnas secrets-konfiguration.

## Tema-konfiguration

Streamlit-temat konfigureras i `.streamlit/config.toml`:

```toml
[theme]
base = "dark"
backgroundColor = "#080b14"
secondaryBackgroundColor = "#0d1220"
textColor = "#e2e8f0"
font = "monospace"
```

Temat ar designat for att matcha Dreyer AI Studios "Mission Control"-estetik med morka toner och indigo-accenter.
