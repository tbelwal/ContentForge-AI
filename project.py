"""Flask application for ContentForge social media content generation.

This module initializes the SQLite database, handles profile management,
creates generated content entries, and serves the main Flask routes.
"""

from flask import Flask, render_template, request, redirect
import sqlite3
from services.content_generator import (
    validate_platform,
    validate_content_type,
    build_prompt,
    generate_content,
)

app = Flask(__name__)


def main():
    """Entry point placeholder for integration or scripting."""
    pass


# Database initialization
# Creates the profiles and generated_content tables if they do not exist.
def init_db():

    conn = sqlite3.connect("contentforge.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS profiles (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            business_name TEXT NOT NULL,

            industry TEXT NOT NULL,

            target_audience TEXT NOT NULL,

            brand_voice TEXT NOT NULL,

            primary_goal TEXT NOT NULL

        )
    """)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS generated_content (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        profile_id INTEGER NOT NULL,

        platform TEXT NOT NULL,

        content_type TEXT NOT NULL,

        topic TEXT NOT NULL,

        prompt TEXT NOT NULL,

        generated_content TEXT NOT NULL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
""")
    conn.commit()
    conn.close()


def save_profile(business_name, industry, target_audience, brand_voice, primary_goal):
    """Persist a new business profile to the database."""

    conn = sqlite3.connect("contentforge.db")
    conn.execute(
        """
        INSERT INTO profiles
        (
            business_name,
            industry,
            target_audience,
            brand_voice,
            primary_goal
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (business_name, industry, target_audience, brand_voice, primary_goal),
    )
    conn.commit()
    conn.close()


def load_profiles():
    """Return all saved profiles ordered from newest to oldest."""

    conn = sqlite3.connect("contentforge.db")

    profiles = conn.execute(
        """
        SELECT *
        FROM profiles
        ORDER BY id DESC
        """
    ).fetchall()

    conn.close()

    return profiles


def get_active_profile():
    """Return the most recently created profile, or None if none exist."""

    profiles = load_profiles()

    if not profiles:
        return None

    return profiles[0]


def save_generated_content(profile_id, platform, content_type, topic, prompt, content):
    """Store generated content output tied to a profile."""

    conn = sqlite3.connect("contentforge.db")

    conn.execute(
        """
        INSERT INTO generated_content
        (
            profile_id,
            platform,
            content_type,
            topic,
            prompt,
            generated_content
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (profile_id, platform, content_type, topic, prompt, content),
    )

    conn.commit()
    conn.close()


def load_generated_content(profile_id):
    """Retrieve the history of generated content for a given profile."""

    conn = sqlite3.connect("contentforge.db")

    content = conn.execute(
        """
        SELECT *
        FROM generated_content
        WHERE profile_id = ?
        ORDER BY created_at DESC
        """,
        (profile_id,),
    ).fetchall()

    conn.close()

    return content


@app.route("/")
def index():
    """Render the home page."""
    return render_template("index.html")


@app.route("/profile", methods=["GET", "POST"])
def profile():
    """Handle profile creation and display saved business profiles."""

    if request.method == "POST":
        save_profile(
            request.form["business_name"],
            request.form["industry"],
            request.form["target_audience"],
            request.form["brand_voice"],
            request.form["primary_goal"],
        )

        return redirect("/profile")

    profiles = load_profiles()

    return render_template("profile.html", profiles=profiles)


@app.route("/generate", methods=["GET", "POST"])
def generate():
    """Render the content generation page and process generation requests."""

    profiles = load_profiles()

    if not profiles:
        return "Please create a profile first"

    selected_profile_id = request.form.get("profile_id")

    if selected_profile_id:
        active_profile = next(
            (profile for profile in profiles if profile[0] == int(selected_profile_id)),
            profiles[0],
        )
    else:
        active_profile = profiles[0]

    if request.method == "POST":
        action = request.form.get("action")

        if action == "load_profile":
            # Render the page with the selected profile loaded.
            return render_template(
                "generate.html",
                profiles=profiles,
                active_profile=active_profile,
                content=None,
            )

        elif action == "generate":
            platform = request.form["platform"]
            content_type = request.form["content_type"]
            goal_type = request.form["goal_type"]
            topic = request.form["topic"]

            # Use the profile default goal when requested.
            if goal_type == "Use Profile Default":
                goal = active_profile[5]
            else:
                goal = goal_type

            if not validate_platform(platform):
                return "Invalid Platform"

            if not validate_content_type(content_type):
                return "Invalid Content Type"

            # Build a prompt and generate content text.
            prompt = build_prompt(
                active_profile[1],
                active_profile[3],
                platform,
                content_type,
                topic,
            )

            content = generate_content(
                active_profile[1],
                active_profile[2],
                active_profile[3],
                active_profile[4],
                goal,
                topic,
                platform,
                content_type,
            )

            save_generated_content(
                active_profile[0],
                platform,
                content_type,
                topic,
                prompt,
                content,
            )

            return render_template(
                "generate.html",
                profiles=profiles,
                active_profile=active_profile,
                content=content,
            )

    return render_template(
        "generate.html",
        profiles=profiles,
        active_profile=active_profile,
        content=None,
    )


@app.route("/history", methods=["GET", "POST"])
def history():
    """Render the generated content history for the selected profile."""

    profiles = load_profiles()

    if not profiles:
        return "Please create a profile first"

    selected_profile_id = request.form.get("profile_id")

    if selected_profile_id:
        active_profile = next(
            (profile for profile in profiles if profile[0] == int(selected_profile_id)),
            profiles[0],
        )
    else:
        active_profile = profiles[0]

    content_history = load_generated_content(active_profile[0])

    return render_template(
        "history.html",
        content_history=content_history,
        profiles=profiles,
        active_profile=active_profile,
    )


if __name__ == "__main__":
    # Ensure the database schema is created before starting the app.
    init_db()
    app.run(debug=True)
