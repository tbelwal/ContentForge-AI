from services.content_generator import (
    validate_platform,
    validate_content_type,
    goal_cta,
    build_prompt,
    generate_content,
)


# Validation tests for supported social media platform names.
def test_validate_platform_valid():
    assert validate_platform("Instagram") is True
    assert validate_platform("Facebook") is True
    assert validate_platform("LinkedIn") is True
    assert validate_platform("X") is True


# Ensure unsupported platforms are rejected by validation.
def test_validate_platform_invalid():
    assert validate_platform("TikTok") is False
    assert validate_platform("YouTube") is False


# Validation tests for supported content type names.
def test_validate_content_type_valid():
    assert validate_content_type("Educational") is True
    assert validate_content_type("Promotional") is True
    assert validate_content_type("Storytelling") is True
    assert validate_content_type("Tips") is True
    assert validate_content_type("Testimonial") is True


# Ensure invalid content types are rejected by validation.
def test_validate_content_type_invalid():
    assert validate_content_type("Random") is False
    assert validate_content_type("News") is False


# Verify the CTA message for lead generation goals.
def test_goal_cta_lead_generation():
    assert goal_cta("Lead Generation") == "Book a consultation today."


# Verify the CTA message for sales goals.
def test_goal_cta_sales():
    assert goal_cta("Sales") == "Contact us to get started."


# Verify fallback CTA message for an unknown goal.
def test_goal_cta_default():
    assert goal_cta("Unknown Goal") == "Learn more today."


# Build the prompt and confirm all input values appear in the generated text.
def test_build_prompt():
    prompt = build_prompt(
        "STEM Labs",
        "Parents of children",
        "Instagram",
        "Educational",
        "Robotics",
    )

    assert "STEM Labs" in prompt
    assert "Parents of children" in prompt
    assert "Instagram" in prompt
    assert "Educational" in prompt
    assert "Robotics" in prompt


# Generate content using a valid educational content type and verify output shape.
def test_generate_content_educational():
    content = generate_content(
        "STEM Labs",
        "Education",
        "Parents",
        "Professional",
        "Lead Generation",
        "Robotics",
        "Instagram",
        "Educational",
    )

    assert isinstance(content, str)
    assert "STEM Labs" in content
    assert "Robotics" in content


# Ensure an unsupported content type returns the expected error message.
def test_generate_content_invalid_type():
    content = generate_content(
        "STEM Labs",
        "Education",
        "Parents",
        "Professional",
        "Lead Generation",
        "Robotics",
        "Instagram",
        "InvalidType",
    )

    assert content == "Unsupported content type"
