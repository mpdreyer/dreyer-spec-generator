# Integration med Dreyer AI Studio -- Deep Dive

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## Oversikt

Dreyer Spec Generator ar designad som en ingangspunkt (entry point) till Dreyer AI Studio-ekosystemet. Nar en specifikation genereras och pushas skapas ett fullstandigt projekt i Supabase som AI Studios 12 agenter kan ta over och bygga vidare pa.

## Vad som skickas till AI Studio

### 1. Projekt (projects-tabellen)

Ett nytt projekt skapas med foljande metadata:

- **name**: Projektnamnet fran input
- **description**: Feature brief (trunkerad till 500 tecken)
- **brief_raw**: Fullstandig feature brief
- **status**: "active"
- **current_phase**: 1 (Discovery)
- **health_score**: 80 (standardvarde)
- **company**: "DTSM"
- **app_category**: "spec"
- **color_hex**: "#6366f1" (indigo -- matchar UI-temat)
- **tech_stack**: ["Claude", "Gemini", "GPT-4o", "Supabase"]
- **requirements**: User stories (om tillgangliga)

### 2. Task (tasks-tabellen)

En task skapas som representerar hela spec-blocket:

- **title**: "[SPEC] User Stories -- {projektnamn}"
- **owner_agent**: Den agent som valts i dropdown (t.ex. "Architetto")
- **phase**: 1
- **status**: "todo"
- **blocks_delivery**: true

### 3. Deliverables (deliverables-tabellen)

Upp till tre deliverables skapas, en per lyckad AI-agent:

| Deliverable | owner_agent | doc_type | phase | phase_label |
|---|---|---|---|---|
| User Stories | Architetto | user_stories | 1 | Discovery |
| Acceptance Criteria + Testfall | Logica | acceptance_criteria | 1 | Discovery |
| Implementation Sketch | Codex | implementation_sketch | 2 | Design |

### 4. Chat-meddelanden (chat_messages-tabellen)

Tva meddelanden laggs till som historik:

**Meddelande 1 (anvandare):**
- role: "user"
- agent: "Mattias"
- model: "human"
- content: Feature briefen med prefix

**Meddelande 2 (system):**
- role: "assistant"
- agent: "SpecGenerator"
- model: "claude+gemini+gpt4o"
- content: Sammanfattning av vilka agenter som genererat vad

## Hur Architetto i AI Studio tar over

Nar projektet ar skapat i Supabase kan AI Studios agenter borja arbeta:

1. **Architetto** laser deliverables och skapar en projektbrief
2. **Logica** validerar acceptance criteria mot user stories
3. **Kontrakto** skapar tekniska kontrakt baserat pa implementation sketch
4. **Nova** identifierar innovationsmojligheter
5. **Codex** fordjupar implementation sketch till detaljerade tekniska beslut

## Kedjan: Input till komplett spec

```
Spec Generator                          AI Studio
─────────────                           ─────────
                                        
Feature Brief ──► Architetto (Claude)    
                  │                      
                  ├─► User Stories ─────► Architetto lager projektbrief
                  │                      │
                  ├─► Logica (Gemini)     ├─► Logica validerar
                  │   │                  │
                  │   └─► AC + Testfall ─► Kontrakto skapar kontrakt
                  │                      │
                  └─► Codex (GPT-4o)     └─► Codex fordjupar
                      │                  
                      └─► Impl. Sketch ─► Nova identifierar innovation
                                        │
                                        └─► Success Criteria
                                            Architecture Decision Records
                                            Risk Assessment
                                            Implementation Plan
```

## Konkret exempel: BankID Login Test

### Input
- **Projektnamn**: BankID Login Test
- **Feature Brief**: "Vi behover ett inloggningssystem med BankID-stod, SSO via Entra ID och fallback till losenord for interna anvandare."
- **Tilldelad agent**: Architetto

### Resultat i Supabase
- **Project ID**: `8408a741-c6e2-4497-825b-9282108fb24c`
- **Status**: active
- **Phase**: 1 (Discovery)

### Skapade deliverables
1. **User Stories** (Architetto): 4 user stories med acceptansvillkor for BankID, SSO, losenord och sessionshantering
2. **Acceptance Criteria** (Logica): 8 acceptance criteria i Given/When/Then-format med 12 testfall
3. **Implementation Sketch** (Codex): Datamodell med users/sessions/auth_methods, 6 API-endpoints, risker kring mutuell TLS

### Vad hander sedan i AI Studio?
1. Architetto i AI Studio laser projektet och skapar en formell projektbrief
2. Logica validerar att acceptance criteria tacker alla user stories
3. Kontrakto skapar API-kontrakt baserat pa implementation sketch
4. Projektet gar vidare till fas 2 (Design) med fordjupade deliverables

## Dataflodets livscykel

```
[Spec Generator]          [Supabase]           [AI Studio]
     │                        │                      │
     │── INSERT project ─────►│                      │
     │── INSERT task ─────────►│                      │
     │── INSERT deliverables ─►│                      │
     │── INSERT chat_msgs ────►│                      │
     │                        │◄── SELECT projects ──│
     │                        │◄── SELECT delivs ────│
     │                        │── UPDATE tasks ──────►│
     │                        │── INSERT new delivs ─►│
     │                        │                      │
```
