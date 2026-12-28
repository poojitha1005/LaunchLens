
import os
import json
import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing.")

genai.configure(api_key=API_KEY)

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

Suggest useful research and development resources.

Project Name: {project_name}
Industry: {industry}
Description: {description}

IMPORTANT:

1. Recommendations must be relevant.
2. Do not randomly change recommendations.
3. Return ONLY valid JSON.
4. Do not include markdown.
5. Provide concise descriptions.

Return exactly this structure:

{{
    "research_papers": [
        {{"title": "", "summary": ""}}
    ],
    "github_projects": [
        {{"name": "", "description": ""}}
    ],
    "datasets": [
        {{"name": "", "description": ""}}
    ],
    "tech_stack": {{
        "frontend": "",
        "backend": "",
        "database": "",
        "ai_framework": "",
        "deployment": ""
    }},
    "roadmap": [
        "", "", "", "", ""
    ]
}}
"""

    print("[LaunchLens] Starting research generation...", flush=True)

    try:
        response = model.generate_content(
            prompt,
            request_options={"timeout": 45}
        )

        if not response.text:
            raise ValueError("Gemini returned empty research data.")

        text = response.text.strip()

        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "").strip()

        result = json.loads(text)

        print("[LaunchLens] Research completed.", flush=True)

        return result

    except Exception as e:
        print(
            f"[LaunchLens] Research failed: {e}",
            flush=True
        )
        raise RuntimeError(
            f"Research generation failed: {str(e)}"
        ) from e
