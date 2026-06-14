from services.gemini_generator import generate_gemini_content

content = generate_gemini_content(
    "STEM Labs",
    "Education",
    "Parents of children aged 10-16",
    "Professional",
    "Lead Generation",
    "Robotics",
    "Instagram",
    "Educational",
)

print(content)
