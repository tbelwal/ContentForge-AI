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
    pass


# Database initialisation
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


# Save business profile to DB Function
def save_profile(business_name, industry, target_audience, brand_voice, primary_goal):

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


# Load business profile from DB
def load_profiles():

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


def get_active_profile():  # Get the active profile from the DB

    profiles = load_profiles()

    if not profiles:
        return None

    return profiles[0]


def save_generated_content(profile_id, platform, content_type, topic, prompt, content):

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
    return render_template("index.html")


@app.route("/profile", methods=["GET", "POST"])
def profile():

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

    latest_profile = get_active_profile()

    if not latest_profile:
        return "Please create a profile first"

    if request.method == "POST":
        platform = request.form["platform"]
        content_type = request.form["content_type"]
        topic = request.form["topic"]

        if not validate_platform(platform):
            return "Invalid Platform"

        if not validate_content_type(content_type):
            return "Invalid Content Type"

        prompt = build_prompt(
            latest_profile[1], latest_profile[3], platform, content_type, topic
        )

        content = generate_content(
            latest_profile[1],  # business_name
            latest_profile[2],  # industry
            latest_profile[3],  # target_audience
            latest_profile[4],  # brand_voice
            latest_profile[5],  # primary_goal
            topic,
            platform,
            content_type,
        )

        save_generated_content(
            latest_profile[0], platform, content_type, topic, prompt, content
        )

        return render_template("generate.html", content=content, profile=latest_profile)

    return render_template("generate.html", content=None, profile=latest_profile)


@app.route("/history")
def history():

    profiles = load_profiles()

    if not profiles:
        return ...

    latest_profile = profiles[0]

    content_history = load_generated_content(latest_profile[0])

    return render_template(
        "history.html", content_history=content_history, profile=latest_profile
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
