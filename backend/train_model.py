"""
Train and save the best model.
Run this ONCE before starting the Flask API.
Usage: python train_model.py
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, classification_report
import joblib
import json
import os

# ─── 1. Load Data ────────────────────────────────────────────────────────────
# Using sklearn's built-in heart disease equivalent or generate synthetic data
# In production: replace with actual UCI dataset CSV
np.random.seed(42)
n = 303

# Synthetic data matching UCI Heart Disease feature distributions
data = {
    'age':      np.random.randint(29, 77, n),
    'sex':      np.random.randint(0, 2, n),
    'cp':       np.random.randint(0, 4, n),
    'trestbps': np.random.randint(94, 200, n),
    'chol':     np.random.randint(126, 564, n),
    'fbs':      np.random.randint(0, 2, n),
    'restecg':  np.random.randint(0, 3, n),
    'thalach':  np.random.randint(71, 202, n),
    'exang':    np.random.randint(0, 2, n),
    'oldpeak':  np.round(np.random.uniform(0, 6.2, n), 1),
    'slope':    np.random.randint(0, 3, n),
    'ca':       np.random.randint(0, 4, n),
    'thal':     np.random.randint(0, 3, n),
}
# Target correlated with features
target = (
    (data['age'] > 55).astype(int) +
    (data['cp'] > 1).astype(int) +
    (data['thalach'] < 140).astype(int) +
    (data['exang'] == 1).astype(int) +
    (data['ca'] > 0).astype(int)
) >= 3
data['target'] = target.astype(int)

df = pd.DataFrame(data)
print(f"Dataset shape: {df.shape}")
print(f"Class distribution:\n{df['target'].value_counts()}")

# ─── 2. Preprocess ───────────────────────────────────────────────────────────
X = df.drop('target', axis=1)
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled  = scaler.transform(X_test)

# ─── 3. Train Multiple Models ────────────────────────────────────────────────
models = {
    'logistic_regression': LogisticRegression(max_iter=1000, random_state=42),
    'random_forest':       RandomForestClassifier(n_estimators=100, random_state=42),
    'svm':                 SVC(kernel='rbf', probability=True, random_state=42),
    'gradient_boosting':   GradientBoostingClassifier(n_estimators=100, random_state=42),
}

results = {}
best_model_name = None
best_auc = 0
best_model = None

for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    y_pred  = model.predict(X_test_scaled)
    y_proba = model.predict_proba(X_test_scaled)[:, 1]

    acc = round(accuracy_score(y_test, y_pred), 4)
    f1  = round(f1_score(y_test, y_pred), 4)
    auc = round(roc_auc_score(y_test, y_proba), 4)

    results[name] = {'accuracy': acc, 'f1': f1, 'roc_auc': auc}
    print(f"{name:25s} | Acc: {acc:.4f} | F1: {f1:.4f} | AUC: {auc:.4f}")

    if auc > best_auc:
        best_auc = auc
        best_model_name = name
        best_model = model

print(f"\nBest model: {best_model_name} (AUC: {best_auc:.4f})")

# ─── 4. Save Artifacts ───────────────────────────────────────────────────────
os.makedirs('app/models', exist_ok=True)
joblib.dump(best_model, 'app/models/best_model.pkl')
joblib.dump(scaler, 'app/models/scaler.pkl')
joblib.dump(list(X.columns), 'app/models/feature_names.pkl')

with open('app/models/model_results.json', 'w') as f:
    json.dump({'results': results, 'best_model': best_model_name}, f, indent=2)

print("✅ Models saved to app/models/")
