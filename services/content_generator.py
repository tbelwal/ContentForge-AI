def validate_platform(platform):

    valid_platforms = ["Instagram", "Facebook", "LinkedIn", "X"]

    return platform in valid_platforms


def validate_content_type(content_type):

    valid_types = ["Educational", "Promotional", "Storytelling", "Testimonial", "Tips"]

    return content_type in valid_types


def build_prompt(business_name, target_audience, platform, content_type, topic):

    return (
        f"Create a {content_type} post "
        f"for {platform} "
        f"about {topic} "
        f"for {target_audience} "
        f"from {business_name}."
    )


def generate_content(prompt):

    return "Generated Content:\n\n" + prompt
