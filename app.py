from flask import Flask, render_template, request
import random

app = Flask(__name__)

odgovori = [
    "Da",
    "Ne",
    "Mogoče",
    "Vprašaj kasneje"
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/vprasaj", methods = ["POST"])
def vprasaj():
    vprasanje = request.form.get("vprasanje")
    odgovor = ""
    if "ljubezen" in vprasanje:
        odgovor = "Kupi raje GPU."
    elif "vikend" in vprasanje:
        odgovor = "TikTok all day."
    elif "denar" in vprasanje:
        odgovor = "Burek only."
    elif "profesor" in vprasanje:
        odgovor = "F speedrun."
    elif "!" in vprasanje:
        odgovor = "Ne kriči."
    else:
        odgovor = random.choice(odgovori)
    return render_template("index.html", vprasanje=vprasanje, odgovor=odgovor)


app.run(debug = True)