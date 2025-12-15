from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)
SCORE_FILE = "scores.json"


def load_scores():
    with open(SCORE_FILE, "r") as f:
        return json.load(f)


def save_scores(data):
    with open(SCORE_FILE, "w") as f:
        json.dump(data, f, indent=2)


@app.route("/")
def home():
    scores = load_scores()
    return render_template(
        "index.html",
        scores_10s=scores["10s"][:10],
        scores_free=scores["free"][:10]
    )


@app.route("/submit/<mode>", methods=["POST"])
def submit_score(mode):
    pseudo = request.form["pseudo"]
    score = int(request.form["score"])

    data = load_scores()
    data[mode].append({"pseudo": pseudo, "score": score})
    data[mode] = sorted(data[mode], key=lambda x: x["score"], reverse=True)

    save_scores(data)
    return redirect("/")


@app.route("/game/10s")
def game_10s():
    return render_template("game_10s.html")


@app.route("/game/free")
def game_free():
    return render_template("game_free.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

