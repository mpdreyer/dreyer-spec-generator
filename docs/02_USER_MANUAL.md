# Anvandarmanual

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

## Starta appen

### Forutsattningar
- Python 3.11 eller hogre
- Installerade beroenden (`pip install -r requirements.txt`)
- Konfigurerad `.streamlit/secrets.toml` med API-nycklar

### Kommando
```bash
cd dreyer-spec-generator
streamlit run app.py
```

Appen oppnas automatiskt i webblasaren pa `http://localhost:8501`.

## Anvandargranssnittet

Granssnittet ar uppdelat i tva kolumner:

### Vanster kolumn -- Input
- **Feature Brief**: Fritext-beskrivning av den feature du vill specificera
- **Projektnamn**: Namn som projektet far i AI Studio
- **Tilldela Agent**: Vilken AI Studio-agent som ska aga projektet
- **GENERERA SPEC**: Startar genereringen
- **Agentkort**: Visar status for varje AI-agent (WAITING / RUNNING / DONE / ERROR)

### Hoger kolumn -- Output
- **User Stories**: Resultat fran Architetto (Claude)
- **Acceptance Criteria + Testfall**: Resultat fran Logica (Gemini)
- **Implementation Sketch**: Resultat fran Codex (GPT-4o)
- **Push-sektion**: Visas nar minst en agent levererat resultat

## Hur man skriver en bra feature brief

En bra feature brief ger AI-agenterna tillrackligt med kontext for att generera relevanta specifikationer.

### Bra exempel

```
Vi behover ett inloggningssystem med BankID-stod, SSO via Entra ID
och fallback till losenord for interna anvandare. Systemet ska
stodja bade desktop och mobil. Sessioner ska vara tidsbegransade
till 30 minuter och anvandare ska kunna valja "kom ihag mig" for
upp till 14 dagar.
```

### Daligt exempel

```
Login-system
```

### Tips for bra briefs
- Beskriv **vem** som ska anvanda featuren
- Beskriv **vad** featuren ska gora
- Namnn specifika teknologier eller integrationer om relevant
- Ange begransningar (tid, sakerhet, prestanda)
- Ge kontext om befintligt system om relevant

## De tre AI-agenterna

### Architetto (Claude Sonnet 4.5)
- **Roll**: Senior Solution Architect och Product Owner
- **Output**: User Stories i formatet "Som [roll] vill jag [handling] sa att [syfte]"
- **Styrka**: Precisa, valstrukturerade stories med preliminara acceptansvillkor
- **Antal**: 3-5 stories beroende pa komplexitet

### Logica (Gemini 2.5 Flash)
- **Roll**: QA Lead och Business Analyst
- **Output**: Acceptance Criteria (Given/When/Then) och Testfall (Happy path + Edge cases)
- **Styrka**: Testbarhet och precision -- varje kriterium ar verifierbart
- **Input**: Tar emot bade feature brief och user stories for kontext

### Codex (GPT-4o)
- **Roll**: Senior Backend-arkitekt
- **Output**: Implementation Sketch med datamodell, API-endpoints, nyckelkomponenter och risker
- **Styrka**: Teknisk bredd -- forstar implikationer over hela stacken
- **Input**: Tar emot bade feature brief och user stories for kontext

## Push-flodet till AI Studio

1. Nar minst en agent har levererat resultat visas push-sektionen
2. Klicka "PUSH TILL AI STUDIO"
3. Systemet skapar:
   - Ett nytt projekt i Supabase
   - En task kopplad till projektet
   - Deliverables for varje lyckad agent-output
   - Chat-meddelanden som logg
4. Du far ett bekraftelsemeddelande med Project ID
5. Projektet ar nu synligt i Dreyer AI Studio

## Felsokningsguide

### "Claude-fel" vid generering
- **Orsak**: Ogiltig eller utgangen ANTHROPIC_API_KEY
- **Losning**: Kontrollera nyckeln i `.streamlit/secrets.toml`

### "Gemini-fel" vid generering
- **Orsak**: Ogiltig GEMINI_API_KEY eller GOOGLE_API_KEY
- **Losning**: Kontrollera att minst en av nycklarna finns i secrets.toml

### "Codex-fel" vid generering
- **Orsak**: Ogiltig eller utgangen OPENAI_API_KEY
- **Losning**: Kontrollera nyckeln i `.streamlit/secrets.toml`

### "Push misslyckades"
- **Orsak**: Problem med Supabase-anslutning eller saknade tabeller
- **Losning**: Kontrollera SUPABASE_URL och SUPABASE_KEY i secrets.toml
- **Losning**: Verifiera att tabellerna projects, tasks, deliverables och chat_messages finns

### Appen startar inte
- **Orsak**: Saknade beroenden
- **Losning**: Kor `pip install -r requirements.txt`
- **Orsak**: Fel Python-version
- **Losning**: Anvand Python 3.11+

### Agentkort visar "ERROR" men inget felmeddelande
- **Orsak**: Natverksproblem eller rate limiting fran API-leverantoren
- **Losning**: Vanta en stund och forsok igen
