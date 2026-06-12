# Validate correct and allowed input for social media platform.
def validate_platform(platform):

    valid_platforms = ["Instagram", "Facebook", "LinkedIn", "X"]

    return platform in valid_platforms


# Validate correct and allowed input for content type.
def validate_content_type(content_type):

    valid_types = ["Educational", "Promotional", "Storytelling", "Testimonial", "Tips"]

    return content_type in valid_types


# Content CTA definition
def goal_cta(primary_goal):

    ctas = {
        "Lead Generation": "Book a consultation today.",
        "Brand Awareness": "Follow us for more insights.",
        "Sales": "Contact us to get started.",
        "Community Building": "Join our growing community.",
    }

    return ctas.get(primary_goal, "Learn more today.")


# Prompt builder function
def build_prompt(business_name, target_audience, platform, content_type, topic):

    return (
        f"Create a {content_type} post "
        f"for {platform} "
        f"about {topic} "
        f"for {target_audience} "
        f"from {business_name}."
    )


# Type based content generator functions.
def generate_educational_post(
    business_name, industry, target_audience, brand_voice, primary_goal, topic, platform
):

    return f"""
            Did you know {topic} can help {target_audience}
            develop valuable skills and confidence?

            At {business_name}, we specialize in {industry}
            and create learning experiences designed to
            deliver meaningful results.

            Our {brand_voice.lower()} approach helps
            participants stay engaged while achieving
            their goals.

            Learn more today.

            #{topic.replace(" ", "")}
            #Education
            #{platform}
            """


def generate_promotional_post(
    business_name, industry, target_audience, brand_voice, primary_goal, topic, platform
):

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

    return f"""
            "What an amazing experience!"

            One of our clients recently shared how
            {business_name} helped them succeed with {topic}.

            We're grateful for their trust.

            #{topic.replace(" ", "")}
            #Testimonial
            #{platform}
            """


# Call content generators based on content type.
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

    return "Unsupported content type"
