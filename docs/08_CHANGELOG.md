# Versionshistorik

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## v0.1.0 -- 2026-05-08 (Initial Release)

### Nya funktioner

- **Tre AI-generatorer**
  - Architetto (Claude Sonnet 4.5) -- User Stories i "Som/vill jag/sa att"-format
  - Logica (Gemini 2.5 Flash) -- Acceptance Criteria (Given/When/Then) och Testfall
  - Codex (GPT-4o) -- Implementation Sketch med datamodell, endpoints och risker

- **Supabase-integration**
  - Skapar projekt i projects-tabellen
  - Skapar tasks med agent-tilldelning
  - Skapar deliverables (en per AI-agent)
  - Loggar chat-meddelanden for sparbarhet

- **Mission Control UI**
  - Morkt tema med JetBrains Mono och Space Grotesk
  - Realtidsstatuskort for varje agent (WAITING / RUNNING / DONE / ERROR)
  - Tva-kolumnslayout med input (vanster) och output (hoger)
  - Push-sektion for att skicka till Dreyer AI Studio

- **Konfiguration**
  - Streamlit dark theme via config.toml
  - API-nycklar via secrets.toml (gitignored)
  - Stod for bade GEMINI_API_KEY och GOOGLE_API_KEY

### Verifierat

- Forsta lyckade end-to-end-korning med "BankID Login Test"
- Project ID: `8408a741-c6e2-4497-825b-9282108fb24c`
- Alla tre agenter levererade korrekt output
- Push till Supabase lyckades -- projektet synligt i AI Studio

### Kanda begransningar

- Generering ar sekventiell (ej parallell)
- Ingen streaming -- anvandaren vantar tills hela svaret ar klart
- Token-tracking ej implementerad (tokens_used och cost_usd ar hardkodade till 0)
- google.generativeai-paketet ar deprecated -- bor migreras till google.genai
