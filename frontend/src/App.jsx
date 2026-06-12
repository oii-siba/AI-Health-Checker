import { useState } from "react";
import "./index.css";

function App() {
  const symptoms = [
    "Fever",
    "Cough",
    "Headache",
    "Cold",
    "Vomiting",
    "Body Pain",
  ];

  const [selectedSymptoms, setSelectedSymptoms] = useState([]);
const [result, setResult] = useState(null);
  const handleCheckbox = (symptom) => {
    if (selectedSymptoms.includes(symptom)) {
      setSelectedSymptoms(
        selectedSymptoms.filter((item) => item !== symptom)
      );
    } else {
      setSelectedSymptoms([...selectedSymptoms, symptom]);
    }
  };
  const startVoice = () => {
     alert("Voice Button Clicked");
  const recognition =
    new window.webkitSpeechRecognition();

  recognition.lang = "en-US";

  recognition.start();

  recognition.onresult = (event) => {
    const text =
      event.results[0][0].transcript;

    alert("You Said: " + text);
  };
};
  const predictDisease = async () => {
  const response = await fetch(
    "http://127.0.0.1:5000/predict",
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        symptoms: selectedSymptoms,
      }),
    }
  );

  const data = await response.json();
console.log("Response:", data);
  setResult(data);
};

  return (
    <div className="container">
      <h1>🏥 AI Health Symptoms Checker</h1>

      <div className="card">
        <h2>Select Symptoms</h2>

        {symptoms.map((symptom, index) => (
          <div key={index} className="symptom">
            <input
              type="checkbox"
              onChange={() => handleCheckbox(symptom)}
            />
            <label>{symptom}</label>
          </div>
        ))}
        <button onClick={startVoice}>
  🎤 Voice Input
</button>

       <button
  onClick={predictDisease}
>
  Predict Disease
</button>

        <hr />

        <h3>Selected Symptoms</h3>

        {selectedSymptoms.length === 0 ? (
          <p>No Symptoms Selected</p>
        ) : (
          <ul>
            {selectedSymptoms.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>
        
        )}
        {result && (
  <div className="result-card">
    <h2>Prediction Result</h2>

    <p>
      <strong>Disease:</strong> {result.disease}
    </p>

    <p>
  <strong>Confidence:</strong> {result.confidence}
</p>

<p>
  <strong>Advice:</strong> {result.advice}
</p>
  </div>
)}
      </div>
    </div>
  );
}

export default App;