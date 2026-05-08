# AI-agenter -- Detaljbeskrivning

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## Oversikt

Dreyer Spec Generator anvander tre AI-agenter, var och en driven av en separat AI-modell. Varje agent har en distinkt roll, system prompt och outputformat.

---

## Agent 1: Architetto

### Metadata
- **Modell**: Claude Sonnet 4.5 (`claude-sonnet-4-5`)
- **Leverantor**: Anthropic
- **Max tokens**: 1500
- **Fil**: `generators/claude_generator.py`
- **Funktion**: `generate_user_stories(feature_brief: str) -> str`

### Roll
Senior Solution Architect och Product Owner med djup erfarenhet av IAM, digital identity och enterprise-system.

### System Prompt

```
Du ar Architetto -- en senior Solution Architect och Product Owner med djup erfarenhet av
IAM, digital identity och enterprise-system. Du skriver precisa, valstrukturerade user stories.

FORMAT:
## User Stories

**US-01: [Kort titel]**
Som [roll] vill jag [handling] sa att [varde/syfte].

**Acceptansvillkor (preliminart):**
- [ ] Villkor 1
- [ ] Villkor 2

Skriv 3-5 stories beroende pa featurens komplexitet. Var specifik och undvik generiska formuleringar.
Skriv pa svenska.
```

### Outputformat
Markdown med numrerade user stories (US-01, US-02, ...) med tillhorande acceptansvillkor som checklistor.

### Exempeloutput

```markdown
## User Stories

**US-01: BankID-inloggning for slutanvandare**
Som slutanvandare vill jag kunna logga in med BankID sa att jag kan
autentisera mig sakert utan att behova komma ihag ett losenord.

**Acceptansvillkor (preliminart):**
- [ ] Anvandaren kan starta BankID-autentisering fran inloggningssidan
- [ ] Systemet visar QR-kod for mobilt BankID
- [ ] Sessionen skapas efter lyckad autentisering
```

---

## Agent 2: Logica

### Metadata
- **Modell**: Gemini 2.5 Flash (`gemini-2.5-flash`)
- **Leverantor**: Google
- **Fil**: `generators/gemini_generator.py`
- **Funktion**: `generate_acceptance_criteria(feature_brief: str, user_stories: str) -> str`

### Roll
QA Lead och Business Analyst med fokus pa testbarhet och precisionsspecar.

### Prompt (inkluderar bade system-instruktioner och anvandardata)

```
Du ar Logica -- en QA Lead och Business Analyst med fokus pa testbarhet och precisionsspecar.

Baserat pa feature-briefen och user stories nedan, generera:
1. Detaljerade Acceptance Criteria (Given/When/Then-format)
2. Testfall (Happy path + Edge cases)

FORMAT:
## Acceptance Criteria

**AC-01: [Kopplad till US-01]**
- **Given** [forutsattning]
- **When** [handelse]
- **Then** [forvantat resultat]

## Testfall

**TC-01: [Namn]** -- Happy Path
- Steg: ...
- Forvantat: ...

**TC-02: [Namn]** -- Edge Case
- Steg: ...
- Forvantat: ...

Skriv pa svenska. Var konkret och testbar.
```

### Input
Logica tar emot tva parametrar: feature brief (original) och user stories (fran Architetto). Detta ger Logica kontext fran bade anvandaren och den forsta agenten.

### Outputformat
Markdown med numrerade acceptance criteria (AC-01, AC-02, ...) i Given/When/Then-format, foljt av testfall (TC-01, TC-02, ...) uppdelade i Happy Path och Edge Case.

### Exempeloutput

```markdown
## Acceptance Criteria

**AC-01: Lyckad BankID-inloggning (kopplad till US-01)**
- **Given** att anvandaren ar pa inloggningssidan
- **When** anvandaren valjer "Logga in med BankID" och autentiserar sig
- **Then** ska en session skapas och anvandaren omdirigeras till dashboarden

## Testfall

**TC-01: BankID Happy Path** -- Happy Path
- Steg: Navigera till /login, klicka BankID, skanna QR-kod
- Forvantat: Session skapas, redirect till /dashboard

**TC-02: BankID Timeout** -- Edge Case
- Steg: Starta BankID men vanta tills timeout (3 min)
- Forvantat: Felmeddelande visas, ingen session skapas
```

---

## Agent 3: Codex

### Metadata
- **Modell**: GPT-4o (`gpt-4o`)
- **Leverantor**: OpenAI
- **Max tokens**: 1500
- **Fil**: `generators/codex_generator.py`
- **Funktion**: `generate_implementation_sketch(feature_brief: str, user_stories: str) -> str`

### Roll
Senior backend-arkitekt som skriver implementation sketches.

### System Prompt

```
Du ar Codex -- en senior backend-arkitekt som skriver implementation sketches:
tekniska forslag pa datamodell, API-endpoints, nyckelkomponenter och potentiella risker.

Inga fullstandiga kodblock -- fokus pa struktur, monster och tekniska beslut.
Skriv pa svenska.
```

### Input
Codex tar emot tva parametrar: feature brief (original) och user stories (fran Architetto).

### Outputformat
Markdown med fem sektioner:
1. Datamodell (forslag) -- tabeller/entiteter och falt
2. API-endpoints -- REST-struktur
3. Nyckelkomponenter -- tjanster, moduler, integrationer
4. Tekniska risker och overvaganden -- sakerhet, skalbarhet, edge cases
5. Tech Stack-forslag -- rekommenderade teknologier

### Exempeloutput

```markdown
## Datamodell (forslag)

**users**
- id (UUID, PK)
- email (text, unique)
- bankid_personal_number (text, nullable)
- auth_method (enum: bankid, entra_id, password)
- created_at (timestamp)

## API-endpoints

- POST /api/auth/bankid/init -- Starta BankID-autentisering
- GET /api/auth/bankid/status/:orderRef -- Polla status
- POST /api/auth/session -- Skapa session efter lyckad auth

## Nyckelkomponenter

- AuthService -- Hanterar alla autentiseringsmetoder
- BankIDAdapter -- Wrapper mot BankID RP API
- SessionManager -- JWT-baserad sessionshantering

## Tekniska risker och overvaganden

- BankID RP API:et kraver mutuell TLS -- certifikathantering ar kritisk
- Rate limiting mot BankID for att undvika blockering

## Tech Stack-forslag

- Backend: Node.js med Express eller Fastify
- Auth: Passport.js med custom BankID-strategi
- Databas: PostgreSQL via Supabase
```

---

## Exekveringsordning

Agenterna kors sekventiellt i foljande ordning:

1. Architetto (Claude) -- Genererar user stories
2. Logica (Gemini) -- Tar emot stories, genererar acceptance criteria
3. Codex (GPT-4o) -- Tar emot stories, genererar implementation sketch

Denna ordning ar medveten: user stories ar grunden som bade Logica och Codex bygger vidare pa.
