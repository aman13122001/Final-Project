import os
import sys
import random
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from utils.url_features import extract_features

MODEL_FILE = os.path.join(os.path.dirname(__file__), "phishing_model.joblib")

SAFE_SAMPLES = [
    "https://example.com",
    "https://www.google.com",
    "https://github.com",
    "https://openai.com",
    "https://docs.python.org/3/",
    "https://www.amazon.com",
    "https://stackoverflow.com/questions",
    "https://react.dev",
]

PHISHING_SAMPLES = [
    "http://login-secure-example.com/login",
    "http://free-gift-card.example.co",
    "https://verify-account.example.com",
    "http://secure-paypal-login.com",
    "http://update-info.example.net",
    "http://bank-account.example.org",
    "https://account-verify.example.info",
    "http://example.com@malicious.com",
]


def build_dataset():
    rows = []
    labels = []
    for url in SAFE_SAMPLES:
        rows.append(extract_features(url))
        labels.append(0)
    for url in PHISHING_SAMPLES:
        rows.append(extract_features(url))
        labels.append(1)

    # generate extra synthetic data
    for _ in range(200):
        url_type = random.choice([0, 1])
        length = random.randint(20, 80) if url_type == 0 else random.randint(30, 110)
        count_at = 0 if url_type == 0 else random.choice([0, 1])
        count_hyphen = random.randint(0, 3) if url_type == 0 else random.randint(1, 6)
        count_question = 0 if url_type == 0 else random.randint(0, 3)
        has_https = 1 if url_type == 0 else random.choice([0, 1])
        has_www = 1 if url_type == 0 else random.choice([0, 1])
        contains_ip = 0 if url_type == 0 else random.choice([0, 1])
        row = [
            length,
            count_at,
            count_hyphen,
            0,
            count_question,
            0,
            random.randint(5, 20),
            random.randint(3, 10),
            random.randint(5, 20),
            random.randint(5, 30),
            random.randint(10, 40),
            has_https,
            has_www,
            random.randint(5, 25),
            random.randint(1, 3),
            contains_ip,
        ]
        rows.append(row)
        labels.append(url_type)

    return np.array(rows), np.array(labels)


def train_and_save_model():
    X, y = build_dataset()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    nn = MLPClassifier(hidden_layer_sizes=(16, 8), max_iter=500, random_state=42)
    hybrid = VotingClassifier(estimators=[("rf", rf), ("nn", nn)], voting="soft")

    hybrid.fit(X_train, y_train)

    predictions = hybrid.predict(X_test)
    print(classification_report(y_test, predictions, target_names=["Safe", "Phishing"]))

    joblib.dump(hybrid, MODEL_FILE)
    print(f"Saved hybrid model to {MODEL_FILE}")


if __name__ == "__main__":
    train_and_save_model()
