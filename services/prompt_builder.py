def get_platform_rules(platform):
    """Return platform-specific content guidelines."""

    rules = {
        "Instagram": """
Platform: Instagram

Length: 80-150 words

Use short paragraphs.

Start with a strong hook.

Use an engaging and conversational tone.

Include 5-10 relevant hashtags.
""",
        "Facebook": """
Platform: Facebook

Length: 100-200 words

Provide more explanation and context.

Encourage discussion and engagement.

Use a friendly and approachable tone.

Include 3-5 relevant hashtags.
""",
        "LinkedIn": """
Platform: LinkedIn

Length: 150-300 words

Use a professional and insightful tone.

Focus on expertise and thought leadership.

Format for readability.

Include 2-3 relevant hashtags.
""",
        "X": """
Platform: X

Length: 30-60 words

Keep the content concise and punchy.

Focus on one key message.

Use 1-3 relevant hashtags.
""",
    }

    return rules.get(platform, "")


def get_content_type_rules(content_type):
    """Return content-type-specific content guidelines."""

    rules = {
        "Educational": """
Content Type: Educational

Teach something useful.

Provide practical value.

Include at least one key insight.

Position the business as a trusted expert.
""",
        "Promotional": """
Content Type: Promotional

Highlight the benefits of the service or offering.

Focus on the problem being solved.

Encourage the reader to take action.
""",
        "Storytelling": """
Content Type: Storytelling

Tell a short and relatable story.

Include a challenge and a positive outcome.

Create emotional engagement.
""",
        "Tips": """
Content Type: Tips

Provide exactly 3 actionable tips.

Keep the advice practical and easy to follow.

Focus on helping the audience achieve a result.
""",
        "Testimonial": """
Content Type: Testimonial

Present a customer success story.

Emphasize positive results and outcomes.

Build trust and credibility.
""",
    }

    return rules.get(content_type, "")


def get_goal_guidance(primary_goal):
    """Return goal-specific guidance for the AI."""

    guidance = {
        "Lead Generation": """
Business Goal: Lead Generation

Encourage the reader to contact the business,
request more information, or start a conversation.
""",
        "Brand Awareness": """
Business Goal: Brand Awareness

Increase familiarity with the business and
encourage the audience to follow and learn more.
""",
        "Sales": """
Business Goal: Sales

Encourage the reader to inquire about or
purchase the product or service.
""",
        "Community Building": """
Business Goal: Community Building

Encourage comments, discussion,
sharing, and audience participation.
""",
    }

    return guidance.get(primary_goal, "")


def build_ai_prompt(
    business_name,
    industry,
    target_audience,
    brand_voice,
    primary_goal,
    topic,
    platform,
    content_type,
):
    """Build a structured prompt for OpenAI content generation."""

    base_instructions = """
You are an expert social media copywriter specializing in helping small businesses create engaging social media content that attracts, educates, and converts their target audience.

Write engaging, original, platform-appropriate content.

The brand voice is one of the most important requirements.
Ensure the tone, language, and style consistently reflect the specified brand voice.

The target audience is one of the most important inputs.
Write specifically for the target audience.
Address their needs, challenges, goals, and interests directly.
Avoid generic content that could apply to anyone.

Avoid generic marketing language.

Make the content specific to the topic.
Avoid vague statements and generic advice.

Generate a natural call-to-action that supports the business goal.

Include relevant hashtags.
"""

    business_context = f"""
Business Name: {business_name}

Industry: {industry}

Target Audience:
{target_audience}

Brand Voice:
{brand_voice}

Topic:
{topic}
"""

    platform_rules = get_platform_rules(platform)

    content_type_rules = get_content_type_rules(content_type)

    goal_guidance = get_goal_guidance(primary_goal)

    final_instructions = """
Create a complete social media post.

The post should include:
- A compelling opening hook
- Main content aligned with the content type
- A natural call-to-action aligned with the business goal
- Platform-appropriate hashtags

Return only the finished post.

Do not include headings, notes, explanations, or commentary.
"""

    prompt = f"""
{base_instructions}

BUSINESS CONTEXT
----------------
{business_context}

Platform:
{platform}

Content Type:
{content_type}


PLATFORM RULES
--------------
{platform_rules}

CONTENT TYPE RULES
------------------
{content_type_rules}

GOAL GUIDANCE
-------------
{goal_guidance}

FINAL INSTRUCTIONS
------------------
{final_instructions}
"""

    return prompt
