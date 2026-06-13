"""Content generation utilities for social media post copy.

This module provides validation helpers, prompt builders, and
content template generators for a variety of social media post types.
"""


def validate_platform(platform):
    """Return True if the requested social media platform is supported."""

    valid_platforms = ["Instagram", "Facebook", "LinkedIn", "X"]
    return platform in valid_platforms


def validate_content_type(content_type):
    """Return True if the requested content type is supported."""

    valid_types = ["Educational", "Promotional", "Storytelling", "Testimonial", "Tips"]
    return content_type in valid_types


def goal_cta(primary_goal):
    """Return a call-to-action string based on the campaign goal."""

    ctas = {
        "Lead Generation": "Book a consultation today.",
        "Brand Awareness": "Follow us for more insights.",
        "Sales": "Contact us to get started.",
        "Community Building": "Join our growing community.",
    }

    # Provide a default CTA when the primary goal is not in the lookup.
    return ctas.get(primary_goal, "Learn more today.")


def build_prompt(business_name, target_audience, platform, content_type, topic):
    """Build a simple prompt string for generating social media copy."""

    return (
        f"Create a {content_type} post "
        f"for {platform} "
        f"about {topic} "
        f"for {target_audience} "
        f"from {business_name}."
    )


def generate_educational_post(
    business_name, industry, target_audience, brand_voice, primary_goal, topic, platform
):
    """Generate a template educational post for a social media platform."""

    return f"""
            Did you know {topic} can help {target_audience}
            develop valuable skills and confidence?

            At {business_name}, we specialize in {industry}
            and create learning experiences designed to
            deliver meaningful results.

            Our {brand_voice.lower()} approach helps
            participants stay engaged while achieving
            their goals.

            {goal_cta(primary_goal)}.

            #{topic.replace(" ", "")}
            #Education
            #{platform}
            """


def generate_promotional_post(
    business_name, industry, target_audience, brand_voice, primary_goal, topic, platform
):
    """Generate a promotional social media post for a business."""

    return f"""
            Looking for support with {topic}?

            At {business_name}, we help {target_audience}
            achieve better outcomes through our expertise
            in {industry}.

            Our {brand_voice.lower()} team is committed
            to helping you succeed.

            Take the next step today.

            #{topic.replace(" ", "")}
            #Promotion
            #{platform}
            """


def generate_storytelling_post(
    business_name, industry, target_audience, brand_voice, primary_goal, topic, platform
):
    """Generate a storytelling post that highlights the brand narrative."""

    return f"""
            Looking for support with {topic}?

            At {business_name}, we help {target_audience}
            achieve better outcomes through our expertise
            in {industry}.

            Our {brand_voice.lower()} team is committed
            to helping you succeed.

            Take the next step today.

            #{topic.replace(" ", "")}
            #Promotion
            #{platform}
            """


def generate_tips_post(
    business_name, industry, target_audience, brand_voice, primary_goal, topic, platform
):
    """Generate a quick tips post with helpful advice and CTA."""

    return f"""
            3 Quick Tips About {topic}

            1. Start small and stay consistent.
            2. Focus on learning fundamentals.
            3. Practice regularly.

            For more guidance, connect with {business_name}.

            #{topic.replace(" ", "")}
            #Tips
            #{platform}
            """


def generate_testimonial_post(
    business_name, industry, target_audience, brand_voice, primary_goal, topic, platform
):
    """Generate a testimonial-style social media post."""

    return f"""
            "What an amazing experience!"

            One of our clients recently shared how
            {business_name} helped them succeed with {topic}.

            We're grateful for their trust.

            #{topic.replace(" ", "")}
            #Testimonial
            #{platform}
            """


def generate_content(
    business_name,
    industry,
    target_audience,
    brand_voice,
    primary_goal,
    topic,
    platform,
    content_type,
):
    """Dispatch content generation to the appropriate template function."""

    if content_type == "Educational":
        return generate_educational_post(
            business_name,
            industry,
            target_audience,
            brand_voice,
            primary_goal,
            topic,
            platform,
        )

    elif content_type == "Promotional":
        return generate_promotional_post(
            business_name,
            industry,
            target_audience,
            brand_voice,
            primary_goal,
            topic,
            platform,
        )

    elif content_type == "Storytelling":
        return generate_storytelling_post(
            business_name,
            industry,
            target_audience,
            brand_voice,
            primary_goal,
            topic,
            platform,
        )

    elif content_type == "Tips":
        return generate_tips_post(
            business_name,
            industry,
            target_audience,
            brand_voice,
            primary_goal,
            topic,
            platform,
        )

    elif content_type == "Testimonial":
        return generate_testimonial_post(
            business_name,
            industry,
            target_audience,
            brand_voice,
            primary_goal,
            topic,
            platform,
        )

    # Return a fallback message when an unsupported content type is provided.
    return "Unsupported content type"
