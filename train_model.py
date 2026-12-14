"""Train the GlucoScope risk model.

Trains on data/dataset.csv (Pima Indians Diabetes dataset, 768 records,
8 clinical features) and writes the artifacts the app loads:

    model/model.pkl     RandomForestClassifier
    model/scaler.pkl    StandardScaler fitted on the training split
    model/metrics.json  dataset/model description and held-out metrics

Run from the repository root:  python train_model.py
"""
import json
import os
import pickle

import pandas as pd
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

DATA_PATH = "data/dataset.csv"
DATASET_DESCRIPTION = "Pima Indians Diabetes dataset (768 patient records, 8 clinical features)"

os.makedirs("model", exist_ok=True)

df = pd.read_csv(DATA_PATH)
X, y = df.drop("Outcome", axis=1), df["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

test_accuracy = accuracy_score(y_test, model.predict(X_test_scaled))
roc_auc = roc_auc_score(y_test, model.predict_proba(X_test_scaled)[:, 1])

with open("model/model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("model/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

with open("model/metrics.json", "w") as f:
    json.dump(
        {
            "dataset": DATASET_DESCRIPTION,
            "model": "RandomForestClassifier(n_estimators=100)",
            "test_accuracy": round(float(test_accuracy), 4),
            "roc_auc": round(float(roc_auc), 4),
            "trained_with": f"scikit-learn {sklearn.__version__}",
        },
        f,
        indent=2,
    )

print(f"trained on {len(df)} records from {DATA_PATH}")
print(f"held-out accuracy {test_accuracy:.4f} | ROC-AUC {roc_auc:.4f}")
print("wrote model/model.pkl, model/scaler.pkl, model/metrics.json")
