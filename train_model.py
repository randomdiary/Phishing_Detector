# ml_train.py

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import VotingClassifier
from sklearn.metrics import classification_report

# Load dataset
data = pd.read_csv("dataset/phishing_urls.csv").dropna()

X = data["URL"]
y = data["Label"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Model
tfidf = TfidfVectorizer(analyzer="char", ngram_range=(3,5), max_features=10000)

lr = LogisticRegression(max_iter=2000, class_weight="balanced")

model = Pipeline([
    ("tfidf", tfidf),
    ("clf", lr)
])

# Train
model.fit(X_train, y_train)

# Evaluate
preds = model.predict(X_test)
print(classification_report(y_test, preds))
import os
os.makedirs("models", exist_ok=True)
# Save model
joblib.dump(model, "models/phishing_model.pkl")
print("✅ Model saved in models/phishing_model.pkl")