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

    # 2. Task för hela spec-blocket
    if stories:
        sb.table("tasks").insert({
            "project_id": project_id,
            "title": f"[SPEC] User Stories — {project_name}",
            "owner_agent": assigned_agent,
            "phase": 1,
            "status": "todo",
            "blocks_delivery": True,
        }).execute()

    # 3. Deliverables — en per AI-agent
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
