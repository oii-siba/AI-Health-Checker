from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app, resources={r"/*": {"origins": "*"}})

@app.route("/")
def home():
    return "AI Health Checker Running"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json
    symptoms = data.get("symptoms", [])

    disease = "Unknown"
    confidence = "60%"
    advice = "Please consult a doctor."

    if "Fever" in symptoms and "Cough" in symptoms:
        disease = "Flu"
        confidence = "92%"
        advice = "Take rest, drink plenty of water."

    elif "Headache" in symptoms:
        disease = "Migraine"
        confidence = "88%"
        advice = "Avoid stress and take proper sleep."

    elif "Cold" in symptoms:
        disease = "Common Cold"
        confidence = "85%"
        advice = "Drink warm water and take rest."

    return jsonify({
        "disease": disease,
        "symptoms": symptoms,
        "confidence": confidence,
        "advice": advice
    })

if __name__ == "__main__":
    app.run(debug=True)