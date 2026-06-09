from flask import Flask, render_template

app = Flask(__name__)


def main():
    pass


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/generate")
def generate():
    return render_template("generate.html")


if __name__ == "__main__":
    app.run(debug=True)
