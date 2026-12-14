import streamlit as st
import pandas as pd
import plotly.express as px
import datetime
import json

# Import Utility Modules
from utils.ui import (
    inject_custom_css, ui_spacer, 
    render_combined_result_card, render_feature_impact, 
    render_clinical_summary, render_interactive_comparison,
    render_empty_state, render_radar_chart
)
from utils.prediction import load_models, predict_risk, generate_clinical_summary, generate_sensitivity_hint
from utils.explainability import get_top_impact_features
from utils.report import generate_pdf_report

st.set_page_config(
    page_title="GlucoScope AI | Diagnostic Platform",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

def init_session_state():
    if 'nav_selection' not in st.session_state:
        st.session_state.nav_selection = "🏠 Home"
    if 'has_results' not in st.session_state:
        st.session_state.has_results = False
    if 'current_results' not in st.session_state:
        st.session_state.current_results = None
    if 'previous_results' not in st.session_state:
        st.session_state.previous_results = None
    if 'history' not in st.session_state:
        st.session_state.history = []
    
    default_inputs = {
        'pregnancies': 0, 'glucose': 120, 'blood_pressure': 70, 
        'skin_thickness': 20, 'insulin': 79, 'bmi': 25.0, 
        'dpf': 0.5, 'age': 30
    }
    for key, val in default_inputs.items():
        if key not in st.session_state:
            st.session_state[key] = val

def apply_preset(preset_type):
    if preset_type == "Healthy Baseline":
        st.session_state.pregnancies = 0; st.session_state.glucose = 90; st.session_state.blood_pressure = 70; st.session_state.skin_thickness = 15; st.session_state.insulin = 30; st.session_state.bmi = 22.0; st.session_state.dpf = 0.3; st.session_state.age = 28
    elif preset_type == "Borderline Case":
        st.session_state.pregnancies = 2; st.session_state.glucose = 140; st.session_state.blood_pressure = 80; st.session_state.skin_thickness = 25; st.session_state.insulin = 110; st.session_state.bmi = 28.5; st.session_state.dpf = 0.6; st.session_state.age = 45
    elif preset_type == "High Risk Example":
        st.session_state.pregnancies = 4; st.session_state.glucose = 180; st.session_state.blood_pressure = 90; st.session_state.skin_thickness = 35; st.session_state.insulin = 200; st.session_state.bmi = 35.0; st.session_state.dpf = 1.2; st.session_state.age = 55

def load_from_history(index):
    hist = st.session_state.history[index]
    data = hist['input_data']
    st.session_state.pregnancies = data['Pregnancies']
    st.session_state.glucose = data['Glucose']
    st.session_state.blood_pressure = data['BloodPressure']
    st.session_state.skin_thickness = data['SkinThickness']
    st.session_state.insulin = data['Insulin']
    st.session_state.bmi = data['BMI']
    st.session_state.dpf = data['DiabetesPedigreeFunction']
    st.session_state.age = data['Age']
    st.session_state.previous_results = st.session_state.current_results
    st.session_state.current_results = hist
    st.session_state.has_results = True

def reset_assessment():
    st.session_state.has_results = False
    st.session_state.previous_results = None
    st.session_state.current_results = None
    st.session_state.history = []
    apply_preset("Healthy Baseline")

@st.cache_data
def load_dataset():
    try: return pd.read_csv("data/dataset.csv")
    except Exception: return pd.DataFrame()

@st.cache_data
def load_model_card():
    """Model card written by train_model.py (dataset, model type, held-out metrics)."""
    try:
        with open("model/metrics.json") as f: return json.load(f)
    except Exception: return None

def render_home():
    st.markdown("<h1 style='font-size: 2.5rem !important; margin-bottom: 0.5rem;'>GlucoScope <span class='gradient-text'>AI</span></h1>", unsafe_allow_html=True)
    st.markdown("<p class='text-muted' style='font-size: 1.1rem; max-width: 600px; margin-bottom: 3rem;'>Enterprise-grade diagnostic risk assessment powered by transparent, mathematically verifiable Explainable AI.</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""<div class="premium-card">
            <h3 style="display: flex; align-items: center; gap: 8px;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"></path></svg> Real-Time Analysis</h3>
            <p class="text-muted" style="font-size: 0.9rem;">Instant probabilistic assessments based on input vitals with high clinical precision.</p>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class="premium-card">
            <h3 style="display: flex; align-items: center; gap: 8px;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><path d="M12 16v-4"></path><path d="M12 8h.01"></path></svg> Explainable AI</h3>
            <p class="text-muted" style="font-size: 0.9rem;">Deep SHAP integrations reveal the exact mathematical drivers behind every clinical decision.</p>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""<div class="premium-card">
            <h3 style="display: flex; align-items: center; gap: 8px;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg> Clinical Reporting</h3>
            <p class="text-muted" style="font-size: 0.9rem;">Export comprehensive diagnostic assessments directly to secure PDF formats.</p>
        </div>""", unsafe_allow_html=True)
        
    ui_spacer(1)
    
    def go_to_assessment():
        st.session_state.nav_selection = "🧪 Clinical Assessment"
        
    st.button("Start Clinical Assessment", width="content", on_click=go_to_assessment)

def render_insights():
    st.markdown("<h1>Data <span class='gradient-text'>Insights</span></h1>", unsafe_allow_html=True)
    ui_spacer(1)
    df = load_dataset()
    if df.empty:
        st.warning("Dataset not found. Please ensure 'data/dataset.csv' exists.")
        return

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Patient Records", f"{len(df):,}")
    col2.metric("Tracked Biomarkers", len(df.columns) - 1)
    col3.metric("Positive Diagnoses", int(df['Outcome'].sum()))
    col4.metric("Baseline Prevalence", f"{(df['Outcome'].mean()*100):.1f}%")
    
    ui_spacer(2)
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.markdown("<h3>Biomarker Distribution Analytics</h3>", unsafe_allow_html=True)
    
    filter_col, chart_col = st.columns([1, 3])
    with filter_col:
        feature = st.selectbox("Select Feature", df.columns[:-1], label_visibility="collapsed")
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"**Mean:** {df[feature].mean():.2f}")
        st.markdown(f"**Std Dev:** {df[feature].std():.2f}")
    with chart_col:
        fig = px.histogram(df, x=feature, color="Outcome", marginal="box", color_discrete_sequence=['#3b82f6', '#ef4444'], opacity=0.85, barmode="overlay")
        
        fig.update_layout(
            margin=dict(l=0, r=0, t=20, b=0), 
            paper_bgcolor="rgba(0,0,0,0)", 
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter, sans-serif", color="#64748b"),
            hoverlabel=dict(bgcolor="rgba(255,255,255,0.9)", font_size=14, font_family="Inter"),
            xaxis=dict(showgrid=True, gridcolor="rgba(226,232,240,0.5)", zeroline=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(226,232,240,0.5)", zeroline=False),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, width="stretch")
    st.markdown('</div>', unsafe_allow_html=True)

def render_prediction():
    st.markdown("<div style='position: sticky; top: 0; z-index: 50; padding: 10px 0; background: var(--bg-main, #FAFAFA);'><h1>Clinical <span class='gradient-text'>Assessment</span></h1></div>", unsafe_allow_html=True)

    card = load_model_card()
    if card:
        st.caption(
            f"Model: {card.get('model', 'RandomForestClassifier')} trained on the {card.get('dataset', 'Pima Indians Diabetes dataset')}. "
            f"Held-out test accuracy {card.get('test_accuracy', 0) * 100:.1f}%, ROC-AUC {card.get('roc_auc', 0):.2f}. "
            "Portfolio demo only: not a medical device and not for clinical use."
        )
    
    model, scaler = load_models()
    if not model or not scaler: return
    feature_names = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']
    
    st.markdown("<div><p style='font-size: 0.85rem; font-weight: 700; color: #71717A; text-transform: uppercase; margin-bottom: 12px; letter-spacing: 0.05em;'>Explore Clinical Scenarios</p></div>", unsafe_allow_html=True)
    pb1, pb2, pb3, _ = st.columns([1, 1, 1, 3])
    with pb1:
        if st.button("🟢 Healthy Baseline", width="stretch"): apply_preset("Healthy Baseline"); st.rerun()
    with pb2:
        if st.button("🟡 Borderline Case", width="stretch"): apply_preset("Borderline Case"); st.rerun()
    with pb3:
        if st.button("🔴 High Risk Example", width="stretch"): apply_preset("High Risk Example"); st.rerun()
        
    ui_spacer(1)
    
    col_form, col_results = st.columns([1, 1.2], gap="large")
    
    with col_form:
        st.markdown('<div class="premium-card">', unsafe_allow_html=True)
        header_col1, header_col2 = st.columns([2, 1])
        with header_col1:
            st.markdown("<h3 style='margin-bottom:0;'>Patient Vitals</h3>", unsafe_allow_html=True)
        with header_col2:
            if st.button("🔄 Reset", key="reset_btn", help="Clear all inputs and history", width="stretch"):
                reset_assessment(); st.rerun()
                
        st.markdown("<p class='text-muted' style='margin-top:8px;'>Adjust physiological measurements and run assessment.</p>", unsafe_allow_html=True)
        
        with st.form("clinical_form"):
            pregnancies = st.number_input("Pregnancies (count)", min_value=0, max_value=20, key="pregnancies")
            glucose = st.slider("Glucose Level (mg/dL)", min_value=0, max_value=300, key="glucose")
            blood_pressure = st.slider("Diastolic Blood Pressure (mm Hg)", min_value=0, max_value=150, key="blood_pressure")
            skin_thickness = st.slider("Triceps Skin Fold (mm)", min_value=0, max_value=100, key="skin_thickness")
            insulin = st.slider("2-Hour Serum Insulin (mu U/ml)", min_value=0, max_value=900, key="insulin")
            bmi = st.number_input("Body Mass Index (BMI)", min_value=0.0, max_value=70.0, format="%.1f", key="bmi")
            dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, format="%.3f", key="dpf")
            age = st.slider("Age (years)", min_value=1, max_value=120, key="age")
            
            ui_spacer(1)
            submitted = st.form_submit_button("Run Diagnostic Assessment")
            
        st.markdown('</div>', unsafe_allow_html=True)

    if submitted:
        input_data = {'Pregnancies': pregnancies, 'Glucose': glucose, 'BloodPressure': blood_pressure, 'SkinThickness': skin_thickness, 'Insulin': insulin, 'BMI': bmi, 'DiabetesPedigreeFunction': dpf, 'Age': age}
        input_df = pd.DataFrame([input_data])
        
        with col_results:
            with st.status("Initializing Diagnostics Engine...", expanded=True) as status:
                st.write("Synthesizing patient vectors...")
                prediction, prob_positive, risk_level, clinical_insight = predict_risk(model, scaler, input_df)
                st.write("Generating SHAP explainability matrices...")
                top_features = get_top_impact_features(model, scaler, input_df, feature_names)
                st.write("Formulating clinical summary...")
                clinical_summary_text = generate_clinical_summary(risk_level, prob_positive, top_features)
                status.update(label="Diagnostic Complete", state="complete", expanded=False)

        st.session_state.previous_results = st.session_state.current_results
        current_res = {'timestamp': datetime.datetime.now().strftime("%H:%M:%S"), 'input_data': input_data, 'risk_level': risk_level, 'prob_positive': prob_positive, 'clinical_insight': clinical_insight, 'top_features': top_features, 'clinical_summary_text': clinical_summary_text}
        st.session_state.current_results = current_res
        st.session_state.history.append(current_res)
        st.session_state.has_results = True

    # Render Right Column Dashboard
    with col_results:
        if not st.session_state.has_results:
            render_empty_state()
        else:
            res = st.session_state.current_results
            
            if st.session_state.previous_results:
                render_interactive_comparison(st.session_state.previous_results, res)
                hint = generate_sensitivity_hint(st.session_state.previous_results['prob_positive'], res['prob_positive'], res['top_features'])
                if hint:
                    st.markdown(f"<div style='background: rgba(14, 165, 233, 0.1); border-left: 4px solid #0ea5e9; padding: 16px 20px; border-radius: 6px; color: #0369a1; font-size: 0.95rem; margin-bottom: 24px;'>{hint}</div>", unsafe_allow_html=True)
            
            render_combined_result_card(res['risk_level'], res['prob_positive'], res['clinical_insight'])
            render_radar_chart(res['input_data'])
            render_clinical_summary(res['clinical_summary_text'])
            
            st.markdown('<div class="premium-card">', unsafe_allow_html=True)
            render_feature_impact(res['top_features'])
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="premium-card">', unsafe_allow_html=True)
            st.markdown("<h3 style='margin-bottom: 4px;'>Official Clinical Report</h3>", unsafe_allow_html=True)
            st.markdown("<p class='text-muted' style='margin-bottom: 20px; font-size: 0.9rem;'>Download the full diagnostic breakdown for patient records in PDF format.</p>", unsafe_allow_html=True)
            
            pdf_buffer = generate_pdf_report(res['input_data'], res['risk_level'], res['prob_positive'], res['clinical_insight'], [(f['feature'], f['value']) for f in res['top_features']])
            st.download_button(label="📄 Download PDF Report", data=pdf_buffer, file_name="clinical_assessment_report.pdf", mime="application/pdf", width="stretch")
            st.markdown('</div>', unsafe_allow_html=True)

def main():
    init_session_state()
    st.sidebar.markdown("""
        <div style="padding: 1rem 0 2rem 0;">
            <h2 style="margin-top: 0; font-weight: 700; font-size: 1.5rem; letter-spacing: -0.02em;">GlucoScope <span style="color: #00B4D8;">AI</span></h2>
            <p style="color: #71717A; font-size: 0.85rem; margin:0;">Enterprise Risk Assessment</p>
        </div>
    """, unsafe_allow_html=True)
    
    theme = st.sidebar.select_slider("Theme", options=["Light", "Dark"], label_visibility="collapsed")
    inject_custom_css(theme)
    
    st.sidebar.markdown("<hr style='margin: 1rem 0;'>", unsafe_allow_html=True)
    menu_options = ["🏠 Home", "📊 Data Insights", "🧪 Clinical Assessment"]
    selection = st.sidebar.radio("Navigation", menu_options, label_visibility="collapsed", key="nav_selection")
    st.sidebar.markdown("<hr style='margin: 1rem 0;'>", unsafe_allow_html=True)
    
    if st.session_state.history:
        st.sidebar.markdown("<div style='font-size: 0.8rem; font-weight: 600; color: #71717A; text-transform: uppercase; margin-bottom: 12px; letter-spacing: 0.05em;'>Assessment History</div>", unsafe_allow_html=True)
        if len(st.session_state.history) > 1:
            first_prob = st.session_state.history[0]['prob_positive']
            last_prob = st.session_state.history[-1]['prob_positive']
            if last_prob < first_prob:
                st.sidebar.markdown("<div style='color: #10b981; font-weight: 500; font-size: 0.85rem; margin-bottom: 16px; background: rgba(16, 185, 129, 0.1); padding: 8px 12px; border-radius: 4px;'>📉 Risk trend decreasing</div>", unsafe_allow_html=True)
            elif last_prob > first_prob:
                st.sidebar.markdown("<div style='color: #ef4444; font-weight: 500; font-size: 0.85rem; margin-bottom: 16px; background: rgba(239, 68, 68, 0.1); padding: 8px 12px; border-radius: 4px;'>📈 Risk trend increasing</div>", unsafe_allow_html=True)
        
        for i, hist in enumerate(reversed(st.session_state.history[-5:])): 
            real_idx = len(st.session_state.history) - 1 - i
            color = "🟢" if hist['risk_level'] == "Low" else "🟡" if hist['risk_level'] == "Moderate" else "🔴"
            if st.sidebar.button(f"{hist['timestamp']} | {color} {hist['prob_positive']*100:.0f}%", key=f"hist_{real_idx}", width="stretch"):
                load_from_history(real_idx); st.rerun()

    st.sidebar.markdown("<div style='margin-top: auto; padding-top: 5rem; color: #A1A1AA; font-size: 0.75rem;'>v7.0 Enterprise Build</div>", unsafe_allow_html=True)
    
    if st.session_state.nav_selection == "🏠 Home": render_home()
    elif st.session_state.nav_selection == "📊 Data Insights": render_insights()
    elif st.session_state.nav_selection == "🧪 Clinical Assessment": render_prediction()

if __name__ == "__main__":
    main()
