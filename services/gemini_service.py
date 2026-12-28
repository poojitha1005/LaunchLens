import os
import json
import google.generativeai as genai

from dotenv import load_dotenv
from prompts.validator_prompt import SYSTEM_PROMPT

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Use deterministic generation settings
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
5. Give the same score when the exact same input is provided.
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

    response = model.generate_content(prompt)

    text = response.text.strip()

    # Remove accidental markdown formatting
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
            "Gemini returned an invalid response. Please try again."
        )

    return result