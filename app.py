from flask import Flask, render_template, redirect, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/profile", methods=["GET", "POST"])
def profile():

    if request.method == "POST":
        business_name = request.form["business_name"]
        industry = request.form["industry"]
        audience = request.form["audience"]

        save_profile(business_name, industry, audience)

        return redirect("/profile")

    return render_template("profile.html")
