from flask import Flask, render_template, request

app = Flask(__name__)

rules = [
    {"conditions": ["demam", "batuk"], "result": "flu"},
    {"conditions": ["nyeri kepala", "mual"], "result": "migren"},
]


def diagnose(symptoms):
    for rule in rules:
        if all(condition in symptoms for condition in rule["conditions"]):
            return rule["result"]
    return "Diagnosis tidak ditemukan"


@app.route("/", methods=["GET", "POST"])
def index():
    diagnosis = ""
    if request.method == "POST":
        user_symptoms = request.form["symptoms"].split(", ")
        user_symptoms = [symptom.strip() for symptom in user_symptoms]
        diagnosis = diagnose(user_symptoms)
    return render_template("index.html", diagnosis=diagnosis)
