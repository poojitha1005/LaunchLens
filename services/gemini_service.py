
import os
import json
import google.generativeai as genai

from dotenv import load_dotenv
from prompts.validator_prompt import SYSTEM_PROMPT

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


def validate_project(
    project_name,
    industry,
    target_users,
    problem_statement
):
    prompt = f"""
{SYSTEM_PROMPT}

IMPORTANT INSTRUCTIONS:

1. Analyze the project objectively.
2. Use the scoring rubric consistently.
3. Return scores as integers from 1 to 10.
4. Do not randomly change scores.
5. Give the same score when exact same input is provided.
6. Return ONLY valid JSON.
7. Do not include markdown or ```json.

Project Name:
{project_name}

Industry:
{industry}

Target Users:
{target_users}

Problem Statement:
{problem_statement}
"""

    print("[LaunchLens] Starting Gemini validation...", flush=True)

    try:
        response = model.generate_content(
            prompt,
            request_options={"timeout": 45}
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        text = response.text.strip()

        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "").strip()

        result = json.loads(text)

        print("[LaunchLens] Validation completed.", flush=True)

        return result

    except Exception as e:
        print(
            f"[LaunchLens] Validation failed: {e}",
            flush=True
        )
        raise RuntimeError(
            f"Project validation failed: {str(e)}"
        ) from e
