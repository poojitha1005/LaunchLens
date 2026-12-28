import os
import json
import google.generativeai as genai

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

generation_config = genai.types.GenerationConfig(
    temperature=0
)

model = genai.GenerativeModel(
    "gemini-2.5-flash",
    generation_config=generation_config
)


def get_research_resources(
    project_name,
    industry,
    description
):

    prompt = f"""
You are an expert software architect and AI mentor.

Suggest useful research and development resources for the following project.

Project Name:
{project_name}

Industry:
{industry}

Description:
{description}

IMPORTANT:

1. Recommendations must be relevant to the project.
2. Do not randomly change recommendations.
3. Return ONLY valid JSON.
4. Do not include markdown.
5. Provide concise descriptions.

Return exactly this structure:

{{
    "research_papers": [
        {{
            "title": "",
            "summary": ""
        }}
    ],

    "github_projects": [
        {{
            "name": "",
            "description": ""
        }}
    ],

    "datasets": [
        {{
            "name": "",
            "description": ""
        }}
    ],

    "tech_stack": {{
        "frontend": "",
        "backend": "",
        "database": "",
        "ai_framework": "",
        "deployment": ""
    }},

    "roadmap": [
        "",
        "",
        "",
        "",
        ""
    ]
}}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    elif text.startswith("```"):
        text = text.replace("```", "")
        text = text.strip()

    try:
        result = json.loads(text)

    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned invalid research data."
        )

    return result