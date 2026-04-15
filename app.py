from flask import Flask, render_template, request
from model import get_recommendations

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    user_input = request.form["user_input"]
    results = get_recommendations(user_input)
    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)