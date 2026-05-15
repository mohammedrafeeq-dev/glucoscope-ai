import shap
import streamlit as st
import numpy as np

@st.cache_data
def generate_shap_explainer(_model, _X_train):
    """Initialize SHAP explainer. Cached for performance."""
    explainer = shap.TreeExplainer(_model)
    return explainer

def get_top_impact_features(model, scaler, input_df, feature_names):
    """Calculate SHAP values and return top contributing features (no plotting)."""
    try:
        preprocessed_input = scaler.transform(input_df)
        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(preprocessed_input)
        
        # For RandomForestClassifier, shap_values is a list of arrays (one per class)
        if isinstance(shap_values, list):
            sv = shap_values[1][0]
        else:
            sv = shap_values[0]
            
        # Extract top features
        feature_importance = np.abs(sv)
        top_indices = np.argsort(feature_importance)[::-1]
        
        # Build dictionary of top 3 features
        top_features = []
        for i in top_indices[:3]:
            feat_name = feature_names[i]
            impact_val = sv[i]
            direction = "increases" if impact_val > 0 else "decreases"
            
            # Simple explanation mappings
            explanations = {
                'Glucose': 'Plasma glucose concentration',
                'BMI': 'Body mass index',
                'Age': 'Patient age',
                'DiabetesPedigreeFunction': 'Genetic influence score',
                'Pregnancies': 'Number of pregnancies',
                'BloodPressure': 'Diastolic blood pressure',
                'SkinThickness': 'Triceps skin fold thickness',
                'Insulin': '2-Hour serum insulin'
            }
            
            top_features.append({
                'feature': feat_name,
                'value': impact_val,
                'direction': direction,
                'explanation': explanations.get(feat_name, 'Patient vital metric')
            })
            
        return top_features
    except Exception as e:
        st.error(f"Error generating SHAP values: {e}")
        return []
