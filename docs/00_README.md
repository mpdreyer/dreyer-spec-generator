# Dreyer Spec Generator -- Projektoversikt

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## Vad ar Dreyer Spec Generator?

Dreyer Spec Generator ar ett Streamlit-baserat verktyg som tar en fritext feature-beskrivning och genererar tre parallella spec-outputs med hjalp av tre olika AI-modeller. Resultatet kan sedan pushas direkt till Dreyer AI Studio via Supabase, dar projektet blir synligt med tasks och deliverables -- redo att tas over av AI Studios 12-agent multi-model architecture.

## Oversikt

Verktyget ar designat for att accelerera den tidiga fasen av produktutveckling -- fran ide till strukturerad specifikation -- genom att utnyttja styrkan hos tre olika AI-modeller parallellt:

| Agent | Modell | Output |
|---|---|---|
| Architetto | Claude Sonnet 4.5 | User Stories (Som / vill jag / sa att) |
| Logica | Gemini 2.5 Flash | Acceptance Criteria (Given/When/Then) + Testfall |
| Codex | GPT-4o | Implementation Sketch (datamodell, endpoints, risker) |

## Varfor tre modeller?

Varje modell har sina styrkor:

- **Claude Sonnet 4.5** (Architetto): Utmarkt pa strukturerat skrivande, forstar nyanser i affarslogik och levererar konsekvent formaterade user stories.
- **Gemini 2.5 Flash** (Logica): Snabb och precis pa analytiska uppgifter som att bryta ned krav till testbara acceptansvillkor.
- **GPT-4o** (Codex): Stark pa teknisk arkitektur och kan forsta implikationer for datamodell, API-design och systemrisker.

## Teknisk stack

- **Frontend/UI**: Streamlit med custom dark theme (Mission Control-estetik)
- **AI-agenter**: Anthropic API, Google Generative AI, OpenAI API
- **Backend/databas**: Supabase (delad med Dreyer AI Studio)
- **Sprak**: Python 3.11+

## Projektstruktur

```
dreyer-spec-generator/
├── .gitignore
├── .streamlit/
│   ├── config.toml          # Tema-konfiguration
│   └── secrets.toml         # API-nycklar (ej i git)
├── app.py                   # Huvudapplikation (Streamlit)
├── supabase_client.py       # Supabase-integration
├── generators/
│   ├── __init__.py
│   ├── claude_generator.py  # Architetto -- User Stories
│   ├── gemini_generator.py  # Logica -- Acceptance Criteria
│   └── codex_generator.py   # Codex -- Implementation Sketch
├── requirements.txt
├── README.md
└── docs/                    # Dokumentation (denna mapp)
```

## Anslutning till Dreyer AI Studio

Spec Generator ar inte en frista ende app -- den ar en ingangspunkt till Dreyer AI Studio-ekosystemet. Nar en spec genereras och pushas skapas:

1. Ett **projekt** i `projects`-tabellen
2. En **task** i `tasks`-tabellen
3. Upp till tre **deliverables** i `deliverables`-tabellen
4. Tva **chat_messages** i `chat_messages`-tabellen (input + sammanfattning)

Dessa ar sedan synliga och redigerbara i Dreyer AI Studio, dar agenterna Architetto, Logica, Nova, Kontrakto och andra kan fortsatta arbetet.

## Forsta lyckade korning

Den 8 maj 2026 genomfordes den forsta lyckade end-to-end-korningen med feature-briefen "BankID Login Test". Projektet skapades i Supabase med Project ID `8408a741-c6e2-4497-825b-9282108fb24c`.
