import streamlit as st
import plotly.graph_objects as go

def inject_custom_css(theme="Light"):
    """Injects a highly attractive, ultra-high-contrast SaaS design."""
    
    if theme == "Dark":
        bg_main = "#03045E"        # Ocean Breeze Deep Navy
        bg_card = "rgba(255, 255, 255, 0.08)" # Slightly more visible card bg
        text_main = "#FFFFFF"      # Pure white for max contrast
        text_muted = "#E0F2FE"     # Very light icy blue for muted text
        border_color = "rgba(202, 240, 248, 0.3)" # Stronger border
        accent = "#00B4D8"         # Bright Cyan buttons
        accent_text = "#000B24"    # Almost black navy for text on cyan buttons
        metric_bg = "rgba(0, 119, 182, 0.25)"
        shadow_base = "0 6px 16px rgba(0, 0, 0, 0.5)"
        focus_ring = "#90E0EF"
        sidebar_bg = "#010230"     # Extremely dark navy for sidebar
    else:
        bg_main = "#F4F9FC"        # Cool soft white
        bg_card = "#FFFFFF"        # Pure white cards
        text_main = "#01122C"      # Extremely dark navy (almost black)
        text_muted = "#004B75"     # Very dark blue for muted text (high contrast)
        border_color = "#90E0EF"   # Cyan borders
        accent = "#005B8F"         # Very dark strong blue for buttons
        accent_text = "#FFFFFF"    # Pure white text on buttons
        metric_bg = "#E0F7FA"      # Very light cyan metric bg
        shadow_base = "0 4px 12px rgba(0, 91, 143, 0.12)"
        focus_ring = "#0077B6"
        sidebar_bg = "#FFFFFF"

    css = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    /* ==========================================
       GLOBAL RESETS & CLEAN LAYOUT
       ========================================== */
    html, body, [class*="css"], p, span, div, label, li, h1, h2, h3, h4, h5, h6 {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        color: {text_main} !important;
    }}
    
    .stApp {{
        background-color: {bg_main} !important;
    }}
    
    /* Clean Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {sidebar_bg} !important;
        border-right: 2px solid {border_color} !important;
    }}
    
    /* Text Muted Classes */
    .text-muted, .text-muted p, p.text-muted, .text-muted span, span.text-muted {{ 
        color: {text_muted} !important; 
        font-size: 0.98rem; 
        line-height: 1.6; 
        font-weight: 500;
    }}
    
    /* Hide Deploy button and Main Menu */
    footer, #MainMenu {{ display: none !important; }}
    header[data-testid="stHeader"] {{ background: transparent !important; }}
    .stAppDeployButton {{ display: none !important; }}
    
    /* ==========================================
       MINIMALIST ENTERPRISE CARDS
       ========================================== */
    .premium-card {{
        background: {bg_card};
        border-radius: 12px;
        padding: 24px;
        border: 1px solid {border_color};
        box-shadow: {shadow_base};
        margin-bottom: 24px;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    .premium-card:hover {{
        transform: translateY(-3px);
        box-shadow: 0 12px 20px -3px rgba(0, 0, 0, 0.15), 0 4px 8px -2px rgba(0, 0, 0, 0.1);
    }}
    
    /* Sticky Form Column */
    [data-testid="column"]:nth-of-type(1) {{
        position: sticky; top: 2rem; align-self: flex-start; z-index: 10;
    }}
    
    /* Elegant gradient for headers */
    .gradient-text {{
        background: linear-gradient(90deg, #0077B6 0%, #00B4D8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        display: inline-block;
        font-weight: 800 !important;
    }}
    
    /* ==========================================
       PRECISION WIDGETS
       ========================================== */
    .stNumberInput input, .stTextInput input, .stSelectbox > div > div {{
        border-radius: 8px !important; 
        border: 2px solid {border_color} !important;
        background-color: {bg_card} !important; 
        padding: 12px 14px !important;
        color: {text_main} !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.05);
    }}
    .stNumberInput input:focus, .stTextInput input:focus, .stSelectbox > div > div:focus-within {{
        border-color: {focus_ring} !important;
        box-shadow: 0 0 0 4px rgba(0, 180, 216, 0.25) !important;
    }}
    
    .stSlider > div > div > div {{ height: 8px !important; border-radius: 4px !important; background: {border_color} !important; }}
    .stSlider > div > div > div > div {{ background: {focus_ring} !important; }}
    
    /* Minimal Primary Buttons */
    .stButton>button, .stDownloadButton>button {{
        background-color: {accent} !important;
        color: {accent_text} !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        padding: 0.6rem 1.2rem !important;
        border-radius: 8px !important;
        border: 2px solid transparent !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2) !important;
    }}
    .stButton>button p, .stButton>button div, .stDownloadButton>button p, .stDownloadButton>button div {{
        color: {accent_text} !important;
        font-weight: 700 !important;
    }}
    .stButton>button:hover, .stDownloadButton>button:hover {{
        background-color: {focus_ring} !important;
        border: 2px solid {text_main} !important;
        box-shadow: 0 8px 16px -1px rgba(0, 0, 0, 0.3) !important;
        transform: translateY(-2px) !important;
    }}
    .stButton>button:hover p, .stButton>button:hover div, .stDownloadButton>button:hover p, .stDownloadButton>button:hover div {{
        color: {text_main} !important;
    }}
    
    /* Sidebar Outline Buttons */
    [data-testid="stSidebar"] .stButton>button, [data-testid="stSidebar"] .stDownloadButton>button {{
        background: {bg_card} !important;
        border: 2px solid {border_color} !important;
        color: {text_main} !important;
        box-shadow: none !important;
        justify-content: flex-start;
    }}
    [data-testid="stSidebar"] .stButton>button p, [data-testid="stSidebar"] .stButton>button div {{
        color: {text_main} !important;
    }}
    [data-testid="stSidebar"] .stButton>button:hover, [data-testid="stSidebar"] .stDownloadButton>button:hover {{
        background: {metric_bg} !important;
        border-color: {focus_ring} !important;
    }}

    /* ==========================================
       PROFESSIONAL RESULT COMPONENTS
       ========================================== */
    .result-card-container {{ 
        padding: 24px; 
        border-radius: 12px; 
        margin-bottom: 24px; 
        border: 2px solid {border_color}; 
        background: {bg_card};
        box-shadow: {shadow_base};
    }}
    
    .feature-item {{
        display: flex; justify-content: space-between; align-items: center;
        padding: 14px 18px; border-radius: 8px; background: {metric_bg};
        margin-bottom: 10px; border: 1px solid {border_color};
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def ui_spacer(height=1):
    for _ in range(height): st.write("")

def render_combined_result_card(risk_level, probability, recommendation):
    # Ultra high contrast colors for the risk level text
    if risk_level == "Low": color, badge_bg = "#059669", "rgba(16, 185, 129, 0.2)"   # Strong Green
    elif risk_level == "Moderate": color, badge_bg = "#D97706", "rgba(245, 158, 11, 0.2)" # Strong Amber
    else: color, badge_bg = "#DC2626", "rgba(239, 68, 68, 0.2)"     # Strong Red
        
    prob_percent = probability * 100
    
    html = f"""
    <div class="result-card-container">
        <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid var(--border-color, #CBD5E1); padding-bottom: 16px; margin-bottom: 16px;">
            <div>
                <div style="font-size: 0.9rem; font-weight: 700; color: var(--text-muted, #64748B); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 4px;">Diagnostic Risk Level</div>
                <div style="display: flex; align-items: center; gap: 8px;">
                    <div style="width: 14px; height: 14px; border-radius: 50%; background-color: {color}; box-shadow: 0 0 10px {color};"></div>
                    <h2 style="margin: 0; font-size: 2rem; font-weight: 800; color: {color} !important;">{risk_level}</h2>
                </div>
            </div>
            <div style="text-align: right;">
                <div style="font-size: 0.9rem; font-weight: 700; color: var(--text-muted, #64748B); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 4px;">Probability</div>
                <h1 style="margin: 0; font-size: 2.5rem !important; font-weight: 900; line-height: 1;">{prob_percent:.1f}%</h1>
            </div>
        </div>
        
        <div style="width: 100%; background-color: var(--metric-bg, #F8FAFC); border-radius: 6px; height: 12px; margin-bottom: 20px; overflow: hidden; border: 1px solid var(--border-color, #CBD5E1);">
            <div style="width: {prob_percent}%; background-color: {color}; height: 100%; border-radius: 6px; transition: width 1s ease-in-out;"></div>
        </div>
        
        <div style="padding: 16px; border-radius: 8px; background-color: {badge_bg}; border-left: 6px solid {color};">
            <p style="margin: 0; font-weight: 700; font-size: 1.05rem; color: var(--text-main, #0F172A) !important;">{recommendation}</p>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_feature_impact(features):
    st.markdown("<h3 style='margin-bottom: 4px; font-weight: 800;'>Key Drivers</h3>", unsafe_allow_html=True)
    st.markdown("<p class='text-muted' style='margin-bottom: 16px;'>Primary metrics influencing the model prediction.</p>", unsafe_allow_html=True)
    
    html = "<div>"
    for f in features:
        direction_color = "#DC2626" if f['direction'] == "increases" else "#059669"
        arrow = "↑" if f['direction'] == "increases" else "↓"
        
        html += f"""
        <div class="feature-item">
            <div>
                <strong style="font-size: 1.05rem; font-weight: 800;">{f['feature']}</strong>
                <div class="text-muted" style="font-size: 0.95rem; margin-top: 4px;">{f['explanation']}</div>
            </div>
            <div style="text-align: right;">
                <span style="color: {direction_color} !important; font-weight: 800; font-size: 1.05rem;">
                    {arrow} {abs(f['value']):.3f} impact
                </span>
            </div>
        </div>
        """
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
    
def render_clinical_summary(summary_text):
    html = f"""
    <div class="premium-card" style="border-left: 6px solid #00B4D8; background-color: rgba(0, 180, 216, 0.1);">
        <h3 style="margin-bottom: 8px; font-size: 1.25rem; color: #0077B6 !important; font-weight: 800;">Clinical Synopsis</h3>
        <p style="font-size: 1.05rem; line-height: 1.7; font-weight: 600;">{summary_text}</p>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_interactive_comparison(prev, curr):
    if not prev or not curr: return
    delta_prob = (curr['prob_positive'] - prev['prob_positive']) * 100
    if delta_prob > 0: delta_str = f"<span style='color: #DC2626 !important; font-weight: 900;'>↑ +{delta_prob:.1f}%</span>"
    elif delta_prob < 0: delta_str = f"<span style='color: #059669 !important; font-weight: 900;'>↓ {delta_prob:.1f}%</span>"
    else: delta_str = f"<span style='color: #64748B !important; font-weight: 900;'>— No Change</span>"

    html = f"""
    <div style="padding: 16px 20px; border-radius: 12px; border: 2px solid var(--border-color, #CBD5E1); background: var(--bg-card, #FFFFFF); margin-bottom: 24px; display: flex; justify-content: space-between; align-items: center; box-shadow: var(--shadow-base);">
        <div>
            <div style="font-size: 0.9rem; font-weight: 700; color: var(--text-muted, #64748B); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 4px;">Previous Risk Assessment</div>
            <div style="font-size: 1.15rem; font-weight: 600;">Risk: <strong style="color: var(--text-main) !important; font-weight: 800;">{prev['risk_level']}</strong></div>
        </div>
        <div style="text-align: right;">
            <div style="font-size: 1.3rem;">{delta_str}</div>
            <div class="text-muted" style="font-size: 0.9rem; margin-top: 2px; font-weight: 600;">Change in probability</div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_empty_state():
    st.markdown("""
    <div class="premium-card" style="display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; border: 3px dashed var(--border-color, #CBD5E1); padding: 64px 24px; box-shadow: none; background: transparent;">
        <div style="margin-bottom: 16px; color: #90E0EF;">
            <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect>
                <line x1="8" y1="21" x2="16" y2="21"></line>
                <line x1="12" y1="17" x2="12" y2="21"></line>
            </svg>
        </div>
        <h3 style="margin-bottom: 8px; font-weight: 800; font-size: 1.5rem;">No Assessment Data</h3>
        <p class="text-muted" style="max-width: 450px; margin-bottom: 24px; font-size: 1.05rem;">
            Please enter the patient vitals in the form or select a predefined clinical scenario to generate a diagnostic assessment.
        </p>
    </div>
    """, unsafe_allow_html=True)

def render_radar_chart(input_data):
    categories = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'Age']
    max_vals = {'Glucose': 200, 'BloodPressure': 120, 'SkinThickness': 60, 'Insulin': 300, 'BMI': 50, 'Age': 80}
    
    values = [min(input_data[cat] / max_vals[cat], 1.0) for cat in categories]
    values += values[:1]
    cats_loop = categories + [categories[0]]
    
    healthy = [90/200, 70/120, 15/60, 30/300, 22/50, 28/80]
    healthy += healthy[:1]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=healthy, theta=cats_loop,
        fill='toself', fillcolor='rgba(16, 185, 129, 0.25)',
        line=dict(color='#059669', width=2, dash='dash'),
        name='Healthy Baseline', hoverinfo='skip'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=values, theta=cats_loop,
        fill='toself', fillcolor='rgba(0, 180, 216, 0.4)',
        line=dict(color='#0077B6', width=3),
        name='Patient Vector',
        hoverinfo='text',
        text=[f"{cat}: {input_data[cat]}" for cat in cats_loop]
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=False, range=[0, 1]),
            angularaxis=dict(
                tickfont=dict(size=13, color='#0077B6', family='Inter', weight='bold'),
                gridcolor='rgba(0, 119, 182, 0.2)', linecolor='rgba(0, 119, 182, 0.2)'
            ),
            bgcolor='rgba(0,0,0,0)'
        ),
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="center", x=0.5, font=dict(size=13, color='#0077B6', weight='bold')),
        margin=dict(l=30, r=30, t=20, b=20),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        height=350
    )
    
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.markdown("<h3 style='margin-bottom: 4px; font-weight: 800; font-size: 1.25rem;'>Physiological Vector Analysis</h3>", unsafe_allow_html=True)
    st.markdown("<p class='text-muted' style='margin-bottom: 8px; font-size: 1rem;'>Multidimensional biomarker mapping against healthy standard ranges.</p>", unsafe_allow_html=True)
    st.plotly_chart(fig, width="stretch", config={'displayModeBar': False})
    st.markdown('</div>', unsafe_allow_html=True)
