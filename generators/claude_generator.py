import anthropic
import streamlit as st

def generate_user_stories(feature_brief: str) -> str:
    client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

    system_prompt = """Du är Architetto — en senior Solution Architect och Product Owner med djup erfarenhet av
IAM, digital identity och enterprise-system. Du skriver precisa, välstrukturerade user stories.

FORMAT:
## User Stories

**US-01: [Kort titel]**
Som [roll] vill jag [handling] så att [värde/syfte].

**Acceptansvillkor (preliminärt):**
- [ ] Villkor 1
- [ ] Villkor 2

Skriv 3-5 stories beroende på featurens komplexitet. Var specifik och undvik generiska formuleringar.
Skriv på svenska."""

    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1500,
        messages=[
            {
                "role": "user",
                "content": f"Generera user stories för följande feature:\n\n{feature_brief}"
            }
        ],
        system=system_prompt
    )
    return message.content[0].text
