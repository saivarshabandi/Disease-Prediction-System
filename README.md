# Heart Disease Risk Demo

A student demo: a React form sends 13 health values to a Flask API, which returns a heart disease
risk estimate. Four scikit-learn classifiers are compared and the one with the best ROC-AUC is used.

**Data:** 303 randomly generated (synthetic) rows with a rule-based label. No real patient data.
The model scores say nothing about real patients. This is not medical advice.

## Run
    cd backend && pip install -r requirements.txt && python train_model.py && cd app && python main.py
    cd frontend && npm install && npm run dev
