# GlucoScope AI 🧬

> **Enterprise-grade diagnostic risk assessment powered by transparent, mathematically verifiable Explainable AI.**

GlucoScope AI is a full-stack, stateful diagnostic dashboard built to analyze physiological biomarkers and predict diabetes risk. Utilizing a tuned Machine Learning model and SHAP (SHapley Additive exPlanations), the platform not only provides real-time probabilistic risk assessments but also transparently maps out the mathematical drivers behind every clinical decision. 

Designed with a high-end, responsive "Ocean Breeze" UI, this application functions as a production-ready template for medical SaaS products.

## ✨ Core Features
*   **Real-Time Diagnostics Engine:** Instant probabilistic assessments based on input vitals (Glucose, BMI, Insulin, etc.).
*   **Explainable AI (XAI):** Deep SHAP integrations reveal the exact mathematical drivers behind every clinical decision via a visual Feature Impact breakdown.
*   **Physiological Vector Analysis:** An interactive Plotly Radar Chart mapping patient vitals against standardized healthy baselines.
*   **Clinical Reporting:** Export comprehensive diagnostic assessments directly to secure PDF formats using `reportlab`.
*   **Stateful Session Management:** Track assessment history during the session, allowing clinicians to perform "what-if" analyses and view risk trend changes instantly.
*   **Premium UI/UX Architecture:** Custom CSS injection featuring a deep slate/ocean breeze aesthetic, glassmorphism, responsive inputs, and fluid micro-animations.

## 🛠️ Technology Stack
*   **Frontend UI:** Streamlit, Custom CSS, Plotly
*   **Machine Learning:** Scikit-Learn, Pandas, NumPy
*   **Explainability:** SHAP
*   **Reporting:** ReportLab (PDF Generation)

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/glucoscope-ai.git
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

## 📂 Project Structure
```text
glucoscope-ai/
├── app.py                     # Main Streamlit application and routing
├── requirements.txt           # Python dependencies
├── data/
│   └── dataset.csv            # Original clinical dataset for EDA
├── model/
│   ├── model.pkl              # Serialized Scikit-Learn Model
│   └── scaler.pkl             # Serialized Data Scaler
└── utils/
    ├── prediction.py          # ML Inference and Clinical Summary Engine
    ├── explainability.py      # SHAP Value computation
    ├── report.py              # PDF Generation Logic
    └── ui.py                  # Custom CSS and Plotly visual components
```

## ⚖️ Disclaimer
*GlucoScope AI is a portfolio project intended for demonstration and educational purposes. It is not a certified medical device and should not be used for actual clinical diagnosis without professional medical oversight.*
