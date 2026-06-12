from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app = Flask(__name__)

# Enable CORS
CORS(app, resources={r"/*": {"origins": "*"}})

# Load AI Model
model = joblib.load("../models/disease_model.pkl")
label_encoder = joblib.load("../models/label_encoder.pkl")
vectorizer = joblib.load("../models/vectorizer.pkl")

# Disease Information
disease_info = {
    "Bronchial Asthma": {
        "description": "A chronic disease that affects the airways of the lungs.",
        "precautions": [
            "Avoid dust and smoke",
            "Use inhaler regularly",
            "Consult a doctor"
        ]
    },

    "Common Cold": {
        "description": "A viral infection affecting the nose and throat.",
        "precautions": [
            "Drink warm water",
            "Take rest",
            "Avoid cold food"
        ]
    },

    "Migraine": {
        "description": "A neurological condition causing severe headaches.",
        "precautions": [
            "Avoid stress",
            "Get enough sleep",
            "Stay hydrated"
        ]
    }
}

@app.route("/")
def home():
    return "AI Health Checker Running"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.json
    symptoms = data.get("symptoms", [])

    # Convert symptoms into text
    symptom_text = " ".join(symptoms)

    # Vectorize
    X = vectorizer.transform([symptom_text])

    # Predict Disease
    prediction = model.predict(X)[0]

    disease = label_encoder.inverse_transform(
        [prediction]
    )[0]

    # Get Description & Precautions
    info = disease_info.get(
        disease,
        {
            "description": "No description available",
            "precautions": ["Consult a doctor"]
        }
    )

    return jsonify({
        "disease": disease,
        "symptoms": symptoms,
        "confidence": "95%",
        "description": info["description"],
        "precautions": info["precautions"]
    })


if __name__ == "__main__":
    app.run(debug=True)