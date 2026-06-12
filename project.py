from flask import Flask, render_template, request, redirect
import sqlite3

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


@app.route("/generate")
def generate():
    return render_template("generate.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
