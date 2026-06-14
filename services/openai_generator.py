"""OpenAI-powered content generation for ContentForge."""

import os
from dotenv import load_dotenv
from openai import OpenAI
from services.content_generator import build_prompt

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://nqiyoamhphztywolejaq.supabase.co/functions/v1/gateway/openai",
)


def generate_ai_content(
    business_name,
    industry,
    target_audience,
    brand_voice,
    primary_goal,
    topic,
    platform,
    content_type,
):
    """Generate social media content using OpenAI."""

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

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.choices[0].message.content
