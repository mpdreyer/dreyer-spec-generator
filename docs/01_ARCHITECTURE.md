# Arkitektur och dataflo de

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## Komponentdiagram

```
┌─────────────────────────────────────────────────────────────┐
│                    DREYER SPEC GENERATOR                     │
│                      (Streamlit app.py)                      │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │  Feature      │  │  Projekt-    │  │  Tilldela    │       │
│  │  Brief        │  │  namn        │  │  Agent       │       │
│  │  (textarea)   │  │  (text)      │  │  (select)    │       │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘       │
│         │                 │                 │                │
│         └────────────┬────┘─────────────────┘                │
│                      │                                       │
│              [GENERERA SPEC]                                 │
│                      │                                       │
│         ┌────────────┼────────────┐                          │
│         ▼            ▼            ▼                          │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐               │
│  │ Architetto │ │   Logica   │ │   Codex    │               │
│  │  (Claude)  │ │  (Gemini)  │ │  (GPT-4o)  │               │
│  │            │ │            │ │            │               │
│  │ User       │ │ Acceptance │ │ Impl.      │               │
│  │ Stories    │ │ Criteria   │ │ Sketch     │               │
│  └─────┬──────┘ └─────┬──────┘ └─────┬──────┘               │
│        │              │              │                       │
│        └──────────┬───┘──────────────┘                       │
│                   │                                          │
│          [PUSH TILL AI STUDIO]                               │
│                   │                                          │
└───────────────────┼──────────────────────────────────────────┘
                    │
                    ▼
         ┌──────────────────┐
         │    SUPABASE       │
         │                   │
         │  projects         │
         │  tasks            │
         │  deliverables     │
         │  chat_messages    │
         └────────┬──────────┘
                  │
                  ▼
         ┌──────────────────┐
         │  DREYER AI STUDIO │
         │  (Next.js app)    │
         │                   │
         │  12 AI-agenter    │
         │  fortsatter       │
         │  arbetet          │
         └──────────────────┘
```

## Dataflo de steg-for-steg

### Steg 1: Input
Anvandaren skriver en feature-beskrivning i fritext, anger ett projektnamn och valjer vilken AI Studio-agent som ska tilldelas projektet.

### Steg 2: Generering (sekventiell)
Tre AI-anrop gors i sekvens:

1. **Architetto (Claude Sonnet 4.5)**: Tar emot feature brief, returnerar user stories i format "Som [roll] vill jag [handling] sa att [syfte]".
2. **Logica (Gemini 2.5 Flash)**: Tar emot feature brief + user stories fran steg 1, returnerar acceptance criteria (Given/When/Then) och testfall.
3. **Codex (GPT-4o)**: Tar emot feature brief + user stories fran steg 1, returnerar implementation sketch med datamodell, endpoints och risker.

### Steg 3: Push till AI Studio
Anvandaren klickar "PUSH TILL AI STUDIO" och foljande skapas i Supabase:

1. **projects**: Nytt projekt med metadata
2. **tasks**: En task kopplad till projektet
3. **deliverables**: 1-3 deliverables (en per lyckad agent)
4. **chat_messages**: Tva meddelanden (anvandare-input + systemsammanfattning)

### Steg 4: AI Studio tar over
Projektet ar nu synligt i Dreyer AI Studio. Agenterna dar kan lasa deliverables, skapa nya tasks och fortsatta arbetet.

## Supabase-tabeller som anvands

### projects
| Falt | Typ | Beskrivning |
|---|---|---|
| id | UUID | Auto-genererat |
| name | text | Projektnamn fran input |
| description | text | Feature brief (max 500 tecken) |
| brief_raw | text | Fullstandig feature brief |
| status | text | Alltid "active" vid skapande |
| current_phase | int | Alltid 1 vid skapande |
| health_score | int | Default 80 |
| token_budget | float | Default 20.0 |
| token_used | float | Default 0.0 |
| company | text | "DTSM" |
| app_category | text | "spec" |
| deployment_mode | text | "cloud" |
| color_hex | text | "#6366f1" (indigo) |
| tech_stack | text[] | ["Claude", "Gemini", "GPT-4o", "Supabase"] |
| requirements | text | User stories (om tillgangliga) |
| deadline | date | Dagens datum |

### tasks
| Falt | Typ | Beskrivning |
|---|---|---|
| project_id | UUID | FK till projects |
| title | text | "[SPEC] User Stories -- {projektnamn}" |
| owner_agent | text | Vald agent fran dropdown |
| phase | int | 1 |
| status | text | "todo" |
| blocks_delivery | bool | true |

### deliverables
| Falt | Typ | Beskrivning |
|---|---|---|
| project_id | UUID | FK till projects |
| title | text | "User Stories" / "Acceptance Criteria + Testfall" / "Implementation Sketch" |
| owner_agent | text | "Architetto" / "Logica" / "Codex" |
| doc_type | text | "user_stories" / "acceptance_criteria" / "implementation_sketch" |
| status | text | "ready" |
| content | text | Genererat innehall |
| phase | int | 1 eller 2 |
| phase_label | text | "Discovery" eller "Design" |

### chat_messages
| Falt | Typ | Beskrivning |
|---|---|---|
| project_id | UUID | FK till projects |
| role | text | "user" eller "assistant" |
| agent | text | "Mattias" eller "SpecGenerator" |
| model | text | "human" eller "claude+gemini+gpt4o" |
| content | text | Meddelandeinnehall |
| tokens_used | int | 0 (ej trackad an) |
| cost_usd | float | 0.0 (ej trackad an) |

## Mappning av spec-output till AI Studio-falt

| Spec Generator output | AI Studio tabell | AI Studio falt |
|---|---|---|
| Feature brief | projects | brief_raw, description |
| User Stories | deliverables | content (doc_type: user_stories) |
| User Stories | projects | requirements |
| Acceptance Criteria | deliverables | content (doc_type: acceptance_criteria) |
| Implementation Sketch | deliverables | content (doc_type: implementation_sketch) |
| Projektnamn | projects | name |
| Vald agent | tasks | owner_agent |
