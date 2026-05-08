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
