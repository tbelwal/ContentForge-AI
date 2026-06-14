import os

from dotenv import load_dotenv
from google import genai

from services.prompt_builder import build_ai_prompt

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_gemini_content(
    business_name,
    industry,
    target_audience,
    brand_voice,
    primary_goal,
    topic,
    platform,
    content_type,
):
    """Generate social media content using Gemini."""

    prompt = build_ai_prompt(
        business_name,
        industry,
        target_audience,
        brand_voice,
        primary_goal,
        topic,
        platform,
        content_type,
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
    except Exception as e:
        print(f"Error generating Gemini content: {e}")
        return "Error generating content. Please try again."

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text
