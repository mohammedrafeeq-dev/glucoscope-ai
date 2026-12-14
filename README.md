<div align="center">
  <h1>🧬 GlucoScope AI</h1>
  <p><em>Enterprise-Grade Diagnostic Risk Assessment powered by Explainable AI</em></p>

  [![Live Demo](https://img.shields.io/badge/Live_Demo-App_Live-00B4D8?style=for-the-badge&logo=streamlit)](https://glucoscope-ai.streamlit.app/)
  [![Python 3.9+](https://img.shields.io/badge/Python-3.9+-03045E?style=for-the-badge&logo=python)](https://www.python.org/)
  [![Scikit-Learn](https://img.shields.io/badge/Scikit_Learn-Machine_Learning-F59E0B?style=for-the-badge&logo=scikit-learn)](https://scikit-learn.org/)
  [![SHAP](https://img.shields.io/badge/SHAP-Explainable_AI-10B981?style=for-the-badge)](https://shap.readthedocs.io/)
</div>

<hr/>

## 🌐 Overview
**GlucoScope AI** is a state-of-the-art, full-stack clinical diagnostic dashboard built to analyze physiological biomarkers and predict diabetes risk with mathematical precision. 

Moving beyond standard "black-box" machine learning, GlucoScope utilizes **SHAP (SHapley Additive exPlanations)** to provide transparent, mathematically verifiable drivers behind every clinical decision. Wrapped in a premium "Ocean Breeze" minimalist UI, it serves as a highly scalable, production-ready template for modern health-tech SaaS products.

---

## ✨ Key Features

### 🧮 Real-Time Diagnostics Engine
Submit patient vitals (Glucose, BMI, Insulin, Skin Thickness, etc.) and receive instant probabilistic risk assessments from a **Random Forest classifier** trained on the public **Pima Indians Diabetes dataset** (768 patient records, 8 clinical features).

### 🔍 Explainable AI (XAI) Integration
Clinicians cannot trust black boxes. GlucoScope AI integrates SHAP to generate a **Feature Impact Breakdown**, clearly showing exactly *why* a specific prediction was made, right down to the specific weight of every biomarker.

### 📊 Physiological Vector Analysis
An interactive Plotly Radar Chart maps real-time patient vitals against standardized healthy medical baselines, offering a rapid, multidimensional visual assessment.

### 📄 Automated PDF Clinical Reporting
Export comprehensive diagnostic assessments directly to secure, professional PDF formats using `reportlab`, ready for Patient Health Records (EHR) integration.

### 🔄 Stateful Session Management
Track assessment history in real-time during a session. Perform interactive "what-if" analyses to see how slight physiological adjustments change the risk trajectory instantly.

---

## 🎨 Enterprise Aesthetics (The "Ocean Breeze" Design)
The application utilizes a custom-injected CSS architecture heavily inspired by Vercel and Linear. 
* **Dynamic Theming:** Seamless switching between deep Slate/Navy (Dark Mode) and Crisp Pale Cyan (Light Mode).
* **Responsive Interactions:** Glassmorphic cards, fluid micro-animations, and precisely calibrated typography.
* **Accessible Visualizations:** High-contrast color mapping for clinical safety.

---

## 🛠️ Technology Stack

| Category | Technologies Used |
| :--- | :--- |
| **Frontend Framework** | `Streamlit`, `HTML5`, `Custom CSS` |
| **Machine Learning** | `Scikit-Learn`, `Pandas`, `NumPy` |
| **AI Explainability** | `SHAP` (SHapley Additive exPlanations) |
| **Data Visualization** | `Plotly`, `Matplotlib` |
| **Reporting & Export** | `ReportLab` |

---

## 📈 Model & Data

| Item | Value |
| :--- | :--- |
| **Dataset** | [Pima Indians Diabetes](https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv) — 768 patient records, 8 clinical features, binary outcome |
| **Model** | `RandomForestClassifier(n_estimators=100)`, features standardised with `StandardScaler` |
| **Held-out test split** | 20% (`random_state=42`) |
| **Test accuracy** | ~72% (ROC-AUC ~0.81) |

Metrics and the dataset description the app displays are written by `train_model.py` into `model/metrics.json`, so the page always states what the deployed model actually is. To rebuild the artifacts:

```bash
python train_model.py   # writes model/model.pkl, model/scaler.pkl, model/metrics.json
```

> **This is a portfolio demo, not a medical device.** Risk scores are illustrative and must not be used for real clinical decisions.

---

## 🚀 Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/mohammedrafeeq-dev/glucoscope-ai.git
cd glucoscope-ai
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch the Application
```bash
python -m streamlit run app.py
```
*The dashboard will automatically open in your default browser at `http://localhost:8501/`.*

---

## 📂 Architecture Overview
```text
glucoscope-ai/
├── app.py                     # Main Streamlit application and session routing
├── requirements.txt           # Environment dependencies
├── data/                      # Clinical datasets for EDA
├── model/                     # Serialized ML Models (PKL)
└── utils/
    ├── prediction.py          # ML Inference and Clinical Summary Engine
    ├── explainability.py      # SHAP Value computation logic
    ├── report.py              # PDF Generation Logic
    └── ui.py                  # Custom CSS and Plotly visual components
```

---

<div align="center">
  <p><i>⚠️ <b>Disclaimer:</b> GlucoScope AI is a portfolio project intended for demonstration and educational purposes. It is not a certified medical device and should not be used for actual clinical diagnosis without professional medical oversight.</i></p>
  <p>Built with ❤️ by Mohamed</p>
</div>
