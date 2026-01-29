from flask import Flask, render_template, request
import sys
import os

# allow access to your existing modules
sys.path.append(os.path.abspath(".."))

from modules.password_strength_analyzer import analyze
from modules.hash_demo import generate_hash

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        password = request.form["password"]
        strength, entropy = analyze(password)
        hashed = generate_hash(password)

        result = {
            "password": password,
            "strength": strength,
            "entropy": round(entropy, 2),
            "hash": hashed
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
