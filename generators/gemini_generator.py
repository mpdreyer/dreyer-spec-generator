import google.generativeai as genai
import streamlit as st

def generate_acceptance_criteria(feature_brief: str, user_stories: str) -> str:
    # Stöd både GEMINI_API_KEY och GOOGLE_API_KEY — matchar AI Studio-konventionen
    api_key = st.secrets.get("GEMINI_API_KEY") or st.secrets.get("GOOGLE_API_KEY")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""Du är Logica — en QA Lead och Business Analyst med fokus på testbarhet och precisionsspecar.

Baserat på feature-briefen och user stories nedan, generera:
1. Detaljerade Acceptance Criteria (Given/When/Then-format)
2. Testfall (Happy path + Edge cases)

FORMAT:
## Acceptance Criteria

**AC-01: [Kopplad till US-01]**
- **Given** [förutsättning]
- **When** [händelse]
- **Then** [förväntat resultat]

## Testfall

**TC-01: [Namn]** — Happy Path
- Steg: ...
- Förväntat: ...

**TC-02: [Namn]** — Edge Case
- Steg: ...
- Förväntat: ...

Skriv på svenska. Var konkret och testbar.

---
FEATURE BRIEF:
{feature_brief}

USER STORIES:
{user_stories}
"""

    response = model.generate_content(prompt)
    return response.text
