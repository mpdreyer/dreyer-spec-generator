# Fullstandig kodexport

Datum: 2026-05-08
Forfattare: Mattias Dreyer / DTSM

---

Denna fil innehaller hela kodbasen for Dreyer Spec Generator exporterad som markdown med syntax highlighting. Avsedd for NotebookLM-inlasning och dokumentationssyften.

---

## app.py

Huvudapplikation -- Streamlit UI med tre AI-agenter och push-funktion.

```python
import streamlit as st
from generators.claude_generator import generate_user_stories
from generators.gemini_generator import generate_acceptance_criteria
from generators.codex_generator import generate_implementation_sketch
from supabase_client import push_to_ai_studio

st.set_page_config(
    page_title="DREYER // SPEC GENERATOR",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600;700&family=Space+Grotesk:wght@300;400;600&display=swap');

:root {
    --bg:        #080b14;
    --surface:   #0d1220;
    --border:    #1a2540;
    --indigo:    #6366f1;
    --indigo-dim:#3f4299;
    --green:     #22c55e;
    --amber:     #f59e0b;
    --red:       #ef4444;
    --text:      #e2e8f0;
    --muted:     #64748b;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Space Grotesk', sans-serif;
}

[data-testid="stHeader"] { background: transparent !important; }
.block-container { padding: 2rem 3rem !important; max-width: 1400px; }

.spec-header {
    border-bottom: 1px solid var(--border);
    padding-bottom: 1.5rem;
    margin-bottom: 2rem;
}
.spec-header h1 {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--indigo);
    letter-spacing: 0.15em;
    margin: 0;
}
.spec-header p {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: var(--muted);
    margin: 0.3rem 0 0 0;
    letter-spacing: 0.08em;
}

.agent-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 0.8rem;
    transition: border-color 0.2s;
}
.agent-card.active { border-color: var(--indigo); }
.agent-card.done   { border-color: var(--green);  }
.agent-card.error  { border-color: var(--red);    }

.agent-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.12em;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 0.3rem;
}
.agent-name {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.95rem;
    font-weight: 600;
    color: var(--text);
    margin-bottom: 0.15rem;
}
.agent-model {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: var(--indigo);
}

.output-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.4rem;
    min-height: 200px;
    margin-bottom: 1rem;
}
.output-panel h3 {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: var(--indigo);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin: 0 0 1rem 0;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid var(--border);
}

.stTextArea textarea {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.85rem !important;
}
.stTextArea textarea:focus {
    border-color: var(--indigo) !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.15) !important;
}

.stSelectbox > div > div {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
}

.stButton > button {
    background: var(--indigo) !important;
    color: white !important;
    border: none !important;
    border-radius: 6px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.08em !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.4rem !important;
    transition: background 0.2s !important;
}
.stButton > button:hover { background: var(--indigo-dim) !important; }
.stButton > button:disabled { background: var(--border) !important; color: var(--muted) !important; }

.status-badge {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 0.1em;
    padding: 0.2rem 0.6rem;
    border-radius: 4px;
    text-transform: uppercase;
}
.status-waiting { background: rgba(100,116,139,0.15); color: var(--muted); }
.status-running { background: rgba(99,102,241,0.15); color: var(--indigo); }
.status-done    { background: rgba(34,197,94,0.15);  color: var(--green); }
.status-error   { background: rgba(239,68,68,0.15);  color: var(--red); }

.push-section {
    background: linear-gradient(135deg, rgba(99,102,241,0.08), rgba(99,102,241,0.03));
    border: 1px solid var(--indigo-dim);
    border-radius: 8px;
    padding: 1.4rem;
    margin-top: 1.5rem;
}
.push-section h3 {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: var(--indigo);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin: 0 0 0.8rem 0;
}

div[data-testid="stMarkdownContainer"] p { color: var(--text) !important; }
div[data-testid="stMarkdownContainer"] li { color: var(--text) !important; }
div[data-testid="stMarkdownContainer"] h4 { color: var(--indigo) !important; font-family: 'JetBrains Mono', monospace; }

label[data-testid="stWidgetLabel"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.7rem !important;
    color: var(--muted) !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}

hr { border-color: var(--border) !important; }
.stSuccess, .stError, .stInfo, .stWarning {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="spec-header">
    <h1>⚡ DREYER // SPEC GENERATOR</h1>
    <p>CLAUDE · GEMINI · CODEX — POWERED BY DREYER AI STUDIO</p>
</div>
""", unsafe_allow_html=True)

# SESSION STATE
for key in ["stories", "criteria", "sketch", "status_claude", "status_gemini", "status_codex", "pushed"]:
    if key not in st.session_state:
        st.session_state[key] = None
if "running" not in st.session_state:
    st.session_state.running = False

# LAYOUT
left, right = st.columns([1, 2], gap="large")

with left:
    st.markdown('<div class="agent-label">Feature Brief</div>', unsafe_allow_html=True)
    feature_input = st.text_area(
        label="feature_brief",
        label_visibility="collapsed",
        placeholder="Beskriv featuren i fritext...\n\nEx: Vi behöver ett inloggningssystem med BankID-stöd, SSO via Entra ID och fallback till lösenord för interna användare.",
        height=160,
        key="feature_input"
    )

    col1, col2 = st.columns(2)
    with col1:
        project_name = st.text_input("PROJEKTNAMN", placeholder="Ex: BankID Login", key="project_name")
    with col2:
        assigned_agent = st.selectbox(
            "TILLDELA AGENT",
            ["Architetto", "Logica", "Kontrakto", "Nova", "Codex", "Datatjej"],
            key="assigned_agent"
        )

    st.markdown("<br>", unsafe_allow_html=True)
    generate_btn = st.button(
        "⚡ GENERERA SPEC",
        disabled=not feature_input or not project_name or st.session_state.running,
        use_container_width=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    def status_html(key, agent, model, role):
        s = st.session_state.get(key)
        if s == "running":
            card_cls, badge_cls, badge_txt = "active", "status-running", "▶ RUNNING"
        elif s == "done":
            card_cls, badge_cls, badge_txt = "done", "status-done", "✓ DONE"
        elif s == "error":
            card_cls, badge_cls, badge_txt = "error", "status-error", "✗ ERROR"
        else:
            card_cls, badge_cls, badge_txt = "", "status-waiting", "○ WAITING"
        return f"""
        <div class="agent-card {card_cls}">
            <div class="agent-label">{role}</div>
            <div class="agent-name">{agent}</div>
            <div style="display:flex;justify-content:space-between;align-items:center;margin-top:0.4rem">
                <span class="agent-model">{model}</span>
                <span class="status-badge {badge_cls}">{badge_txt}</span>
            </div>
        </div>
        """

    agents_placeholder = st.empty()
    def render_agents():
        agents_placeholder.markdown(
            status_html("status_claude", "Architetto / Claude", "claude-sonnet-4-5", "USER STORIES") +
            status_html("status_gemini", "Logica / Gemini", "gemini-2.5-flash", "ACCEPTANCE CRITERIA") +
            status_html("status_codex", "Codex / GPT-4o", "gpt-4o", "IMPLEMENTATION SKETCH"),
            unsafe_allow_html=True
        )
    render_agents()

with right:
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="output-panel"><h3>📋 User Stories</h3>', unsafe_allow_html=True)
        stories_placeholder = st.empty()
        if st.session_state.stories:
            stories_placeholder.markdown(st.session_state.stories)
        else:
            stories_placeholder.markdown('<p style="color:#64748b;font-family:JetBrains Mono,monospace;font-size:0.75rem">Väntar på input...</p>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="output-panel"><h3>✅ Acceptance Criteria + Testfall</h3>', unsafe_allow_html=True)
        criteria_placeholder = st.empty()
        if st.session_state.criteria:
            criteria_placeholder.markdown(st.session_state.criteria)
        else:
            criteria_placeholder.markdown('<p style="color:#64748b;font-family:JetBrains Mono,monospace;font-size:0.75rem">Väntar på input...</p>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="output-panel"><h3>🔧 Implementation Sketch</h3>', unsafe_allow_html=True)
    sketch_placeholder = st.empty()
    if st.session_state.sketch:
        sketch_placeholder.markdown(st.session_state.sketch)
    else:
        sketch_placeholder.markdown('<p style="color:#64748b;font-family:JetBrains Mono,monospace;font-size:0.75rem">Väntar på input...</p>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    push_placeholder = st.empty()

# GENERATION LOGIC
if generate_btn and feature_input and project_name:
    st.session_state.running = True
    st.session_state.pushed = None

    st.session_state.status_claude = "running"
    render_agents()
    try:
        stories_placeholder.markdown("*Genererar user stories...*")
        stories = generate_user_stories(feature_input)
        st.session_state.stories = stories
        stories_placeholder.markdown(stories)
        st.session_state.status_claude = "done"
    except Exception as e:
        st.session_state.status_claude = "error"
        stories_placeholder.markdown(f"❌ Claude-fel: {e}")
    render_agents()

    st.session_state.status_gemini = "running"
    render_agents()
    try:
        criteria_placeholder.markdown("*Genererar acceptance criteria...*")
        criteria = generate_acceptance_criteria(feature_input, st.session_state.stories or "")
        st.session_state.criteria = criteria
        criteria_placeholder.markdown(criteria)
        st.session_state.status_gemini = "done"
    except Exception as e:
        st.session_state.status_gemini = "error"
        criteria_placeholder.markdown(f"❌ Gemini-fel: {e}")
    render_agents()

    st.session_state.status_codex = "running"
    render_agents()
    try:
        sketch_placeholder.markdown("*Genererar implementation sketch...*")
        sketch = generate_implementation_sketch(feature_input, st.session_state.stories or "")
        st.session_state.sketch = sketch
        sketch_placeholder.markdown(sketch)
        st.session_state.status_codex = "done"
    except Exception as e:
        st.session_state.status_codex = "error"
        sketch_placeholder.markdown(f"❌ Codex-fel: {e}")
    render_agents()

    st.session_state.running = False

# PUSH TO AI STUDIO
if st.session_state.stories or st.session_state.criteria or st.session_state.sketch:
    with push_placeholder.container():
        st.markdown('<div class="push-section"><h3>🚀 Skicka till Dreyer AI Studio</h3></div>', unsafe_allow_html=True)
        push_col1, push_col2 = st.columns([2, 1])
        with push_col1:
            st.caption("Sparar projektet i Supabase med tasks + deliverables synliga i AI Studio")
        with push_col2:
            push_btn = st.button(
                "📤 PUSH TILL AI STUDIO",
                use_container_width=True,
                disabled=st.session_state.pushed == "done"
            )
        if push_btn:
            with st.spinner("Skickar till AI Studio..."):
                try:
                    result = push_to_ai_studio(
                        project_name=project_name,
                        feature_brief=feature_input,
                        assigned_agent=assigned_agent,
                        stories=st.session_state.stories,
                        criteria=st.session_state.criteria,
                        sketch=st.session_state.sketch
                    )
                    st.session_state.pushed = "done"
                    st.success(f"✓ Projekt '{project_name}' skapat i AI Studio! Project ID: {result['project_id']}")
                except Exception as e:
                    st.error(f"Push misslyckades: {e}")
```

---

## supabase_client.py

Supabase-integration -- skapar projekt, tasks, deliverables och chat-logg.

```python
import streamlit as st
from supabase import create_client, Client
from datetime import date

def get_client() -> Client:
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)

def push_to_ai_studio(
    project_name: str,
    feature_brief: str,
    assigned_agent: str,
    stories: str | None,
    criteria: str | None,
    sketch: str | None
) -> dict:
    sb = get_client()

    # 1. Skapa projekt
    project_data = {
        "name": project_name,
        "description": feature_brief[:500],
        "brief_raw": feature_brief,
        "status": "active",
        "current_phase": 1,
        "health_score": 80,
        "token_budget": 20.0,
        "token_used": 0.0,
        "company": "DTSM",
        "app_category": "spec",
        "deployment_mode": "cloud",
        "color_hex": "#6366f1",
        "tech_stack": ["Claude", "Gemini", "GPT-4o", "Supabase"],
        "requirements": stories or "",
        "deadline": str(date.today()),
    }
    proj_resp = sb.table("projects").insert(project_data).execute()
    project_id = proj_resp.data[0]["id"]

    # 2. Task for hela spec-blocket
    if stories:
        sb.table("tasks").insert({
            "project_id": project_id,
            "title": f"[SPEC] User Stories — {project_name}",
            "owner_agent": assigned_agent,
            "phase": 1,
            "status": "todo",
            "blocks_delivery": True,
        }).execute()

    # 3. Deliverables -- en per AI-agent
    deliverables = []
    if stories:
        deliverables.append({
            "project_id": project_id,
            "title": "User Stories",
            "owner_agent": "Architetto",
            "doc_type": "user_stories",
            "status": "ready",
            "content": stories,
            "phase": 1,
            "phase_label": "Discovery",
        })
    if criteria:
        deliverables.append({
            "project_id": project_id,
            "title": "Acceptance Criteria + Testfall",
            "owner_agent": "Logica",
            "doc_type": "acceptance_criteria",
            "status": "ready",
            "content": criteria,
            "phase": 1,
            "phase_label": "Discovery",
        })
    if sketch:
        deliverables.append({
            "project_id": project_id,
            "title": "Implementation Sketch",
            "owner_agent": "Codex",
            "doc_type": "implementation_sketch",
            "status": "ready",
            "content": sketch,
            "phase": 2,
            "phase_label": "Design",
        })

    if deliverables:
        sb.table("deliverables").insert(deliverables).execute()

    # 4. Chat-logg
    sb.table("chat_messages").insert({
        "project_id": project_id,
        "role": "user",
        "agent": "Mattias",
        "model": "human",
        "content": f"**Spec Generator input:**\n\n{feature_brief}",
        "tokens_used": 0,
        "cost_usd": 0.0,
    }).execute()

    sb.table("chat_messages").insert({
        "project_id": project_id,
        "role": "assistant",
        "agent": "SpecGenerator",
        "model": "claude+gemini+gpt4o",
        "content": "Spec genererad med 3 AI-agenter:\n- **Architetto (Claude)**: User Stories\n- **Logica (Gemini)**: Acceptance Criteria\n- **Codex (GPT-4o)**: Implementation Sketch",
        "tokens_used": 0,
        "cost_usd": 0.0,
    }).execute()

    return {"project_id": project_id, "project_name": project_name}
```

---

## generators/claude_generator.py

Architetto -- User Stories via Claude Sonnet 4.5.

```python
import anthropic
import streamlit as st

def generate_user_stories(feature_brief: str) -> str:
    client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

    system_prompt = """Du ar Architetto -- en senior Solution Architect och Product Owner med djup erfarenhet av
IAM, digital identity och enterprise-system. Du skriver precisa, valstrukturerade user stories.

FORMAT:
## User Stories

**US-01: [Kort titel]**
Som [roll] vill jag [handling] sa att [varde/syfte].

**Acceptansvillkor (preliminart):**
- [ ] Villkor 1
- [ ] Villkor 2

Skriv 3-5 stories beroende pa featurens komplexitet. Var specifik och undvik generiska formuleringar.
Skriv pa svenska."""

    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1500,
        messages=[
            {
                "role": "user",
                "content": f"Generera user stories for foljande feature:\n\n{feature_brief}"
            }
        ],
        system=system_prompt
    )
    return message.content[0].text
```

---

## generators/gemini_generator.py

Logica -- Acceptance Criteria och Testfall via Gemini 2.5 Flash.

```python
import google.generativeai as genai
import streamlit as st

def generate_acceptance_criteria(feature_brief: str, user_stories: str) -> str:
    # Stod bade GEMINI_API_KEY och GOOGLE_API_KEY -- matchar AI Studio-konventionen
    api_key = st.secrets.get("GEMINI_API_KEY") or st.secrets.get("GOOGLE_API_KEY")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""Du ar Logica -- en QA Lead och Business Analyst med fokus pa testbarhet och precisionsspecar.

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

---
FEATURE BRIEF:
{feature_brief}

USER STORIES:
{user_stories}
"""

    response = model.generate_content(prompt)
    return response.text
```

---

## generators/codex_generator.py

Codex -- Implementation Sketch via GPT-4o.

```python
from openai import OpenAI
import streamlit as st

def generate_implementation_sketch(feature_brief: str, user_stories: str) -> str:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

    system_prompt = """Du ar Codex -- en senior backend-arkitekt som skriver implementation sketches:
tekniska forslag pa datamodell, API-endpoints, nyckelkomponenter och potentiella risker.

Inga fullstandiga kodblock -- fokus pa struktur, monster och tekniska beslut.
Skriv pa svenska."""

    user_message = f"""Generera en implementation sketch for:

FEATURE:
{feature_brief}

USER STORIES (for kontext):
{user_stories}

---
Inkludera:
## Datamodell (forslag)
Tabeller/entiteter och viktiga falt

## API-endpoints
REST eller annan relevant struktur

## Nyckelkomponenter
Tjanster, moduler, integrationer att bygga

## Tekniska risker & overvaganden
Sakerhet, skalbarhet, edge cases att hantera

## Tech Stack-forslag
Rekommenderade teknologier baserat pa featuren
"""

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        max_tokens=1500
    )
    return response.choices[0].message.content
```

---

## requirements.txt

```
streamlit>=1.35.0
anthropic>=0.25.0
openai>=1.30.0
google-generativeai>=0.7.0
supabase>=2.4.0
```

---

## .streamlit/config.toml

```toml
[theme]
base = "dark"
backgroundColor = "#080b14"
secondaryBackgroundColor = "#0d1220"
textColor = "#e2e8f0"
font = "monospace"
```
