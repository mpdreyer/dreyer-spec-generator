# Framtida ideer och backlog

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## Prioritet 1 -- Nasta steg

### Lagga till DeepSeek som "Risico" for sakerhetsgranskning
- Ny agent: Risico (DeepSeek)
- Roll: Sakerhetsgranskare och riskanalytiker
- Output: Sakerhetsanalys, OWASP-mappning, hotmodell
- API-nyckel finns redan i secrets (DEEPSEEK_API_KEY)
- Ny fil: `generators/deepseek_generator.py`

### Streaming-output istallet for vantan
- Anvand Streamlits `st.write_stream()` for att visa output i realtid
- Varje agent streamar sitt svar medan nasta agent kan borja
- Forbattrar anvandarupplevelsen avsevart for langre genereringar

### Migrera fran google.generativeai till google.genai
- Nuvarande paket ar deprecated
- Byt till `google-genai` med uppdaterad API-syntax
- Se: https://github.com/google-gemini/deprecated-generative-ai-python

## Prioritet 2 -- Forbattringar

### Automatisk delegering till AI Studio-agent
- Baserat pa feature-typ (t.ex. IAM, UI, data) valj ratt agent automatiskt
- Anvand en enkel klassificering av feature brief for att foreslaga agent
- Sparar tid for anvandaren och sakerstaller bra matchning

### Token-tracking och kostnadsberakning
- Tracka faktisk token-anvandning per API-anrop
- Berakna kostnad baserat pa respektive modells prissattning
- Spara i tokens_used och cost_usd-falten i chat_messages
- Visa total kostnad per spec-generering i UI

### Export till Confluence/Jira direkt
- Knapp for att exportera user stories till Jira som issues
- Knapp for att exportera acceptance criteria till Confluence som sida
- Kraver Atlassian API-nyckel i secrets

## Prioritet 3 -- Framtida vision

### Integrera med BloxAi-pipeline
- Nar BloxAi-pipeline ar redo kan genererade specs skickas dit
- Automatisera hela kedjan: spec -> design -> implementation -> test

### Parallell generering
- Kor alla tre agenter samtidigt istallet for sekventiellt
- Anvand asyncio eller threading for att parallellisera API-anropen
- Logica och Codex ar oberoende av varandra (bada behover bara stories)
- Potentiell tidsbesparning: 60-70% av total genereringstid

### Versionshantering av specs
- Spara varje generering som en version
- Mojlighet att jamfora tva versioner av samma feature
- Rollback till tidigare version om ny generering ar samre

### Feedback-loop fran AI Studio
- AI Studio-agenterna skickar tillbaka feedback pa spec-kvalitet
- Spec Generator anvander feedback for att forbattra framtida genereringar
- Closed-loop-system for kontinuerlig forbattring

### Multi-tenant-stod
- Stod for flera foretag/team
- Varje team har sin egen Supabase-instans eller schema
- Delad UI med tenant-valjare

### Prompt-bibliotek
- Sparade feature briefs som mallar
- Kategoriserade efter typ (IAM, e-handel, API, UI, etc.)
- Mojlighet att dela briefs mellan teammedlemmar
