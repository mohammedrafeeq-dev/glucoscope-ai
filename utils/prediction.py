import pickle

import sklearn
import streamlit as st

@st.cache_resource
def load_models():
    """Load the trained model and scaler from pickle files."""
    try:
        with open("model/model.pkl", "rb") as f:
            model = pickle.load(f)
        with open("model/scaler.pkl", "rb") as f:
            scaler = pickle.load(f)
        return model, scaler
    except Exception as e:
        st.error(
            f"Error loading models: {type(e).__name__}: {e}. "
            "Ensure model.pkl and scaler.pkl are in the model/ directory and that "
            f"scikit-learn matches requirements.txt (this runtime has scikit-learn {sklearn.__version__})."
        )
        return None, None

def predict_risk(model, scaler, input_df):
    """Apply preprocessing and return prediction, probability, risk level, and insight."""
    preprocessed_data = scaler.transform(input_df)
    prediction = model.predict(preprocessed_data)[0]
    probabilities = model.predict_proba(preprocessed_data)[0]
    prob_positive = probabilities[1]
    
    if prob_positive < 0.35:
        risk_level = "Low"
        clinical_insight = "Maintain healthy habits. No immediate interventions required based on current model assessment."
    elif prob_positive < 0.65:
        risk_level = "Moderate"
        clinical_insight = "Lifestyle modifications advised. Consider scheduling a routine clinical follow-up."
    else:
        risk_level = "High"
        clinical_insight = "Immediate clinical screening recommended. Predictive metrics indicate elevated risk."
        
    return prediction, prob_positive, risk_level, clinical_insight

def generate_clinical_summary(risk_level, prob_positive, top_features):
    """Generates a human-readable clinical summary incorporating top features."""
    if not top_features:
        return f"The patient shows a {risk_level.lower()} likelihood of diabetes ({prob_positive*100:.1f}% probability)."
    
    primary_feat = top_features[0]['feature']
    secondary_feat = top_features[1]['feature'] if len(top_features) > 1 else ""
    
    impact_text = f"primarily influenced by {primary_feat}"
    if secondary_feat:
        impact_text += f" and {secondary_feat}"
        
    summary = f"The patient presents a {risk_level.lower()} risk profile ({prob_positive*100:.1f}% probability) for diabetes development. This assessment is {impact_text}."
    
    return summary

def generate_sensitivity_hint(prev_prob, curr_prob, top_features):
    """Generates an expert-like hint explaining the delta."""
    if prev_prob is None or curr_prob is None or not top_features:
        return None
        
    delta = curr_prob - prev_prob
    if abs(delta) < 0.01:
        return "Risk levels remained largely stable despite recent input adjustments."
        
    primary_feat = top_features[0]['feature']
    
    if delta < 0:
        return f"💡 **Clinical Insight:** The reduction in {primary_feat} had the strongest impact on lowering the overall risk profile."
    else:
        return f"💡 **Clinical Insight:** Increases in risk are strongly correlated with recent adjustments to {primary_feat}."
