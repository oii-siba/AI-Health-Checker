import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Dataset Load
df = pd.read_csv("../dataset/dataset.csv")

print("Dataset Loaded Successfully")
print(df.shape)

# Missing Value Fill
df = df.fillna("")

# Symptoms Columns
symptom_cols = [col for col in df.columns if col != "Disease"]

# Convert Symptoms to Text
X = df[symptom_cols].astype(str)

# Join all symptoms into one string
X = X.apply(lambda row: " ".join(row.values), axis=1)

# Encode Disease
le = LabelEncoder()
y = le.fit_transform(df["Disease"])

# Simple Feature Encoding
from sklearn.feature_extraction.text import CountVectorizer

cv = CountVectorizer()
X = cv.fit_transform(X)

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)

print(f"Accuracy: {acc*100:.2f}%")

# Save Files
joblib.dump(model, "../models/disease_model.pkl")
joblib.dump(le, "../models/label_encoder.pkl")
joblib.dump(cv, "../models/vectorizer.pkl")

print("Model Saved Successfully")