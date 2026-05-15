from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import io
import datetime

def generate_pdf_report(input_data, risk_level, prob_positive, clinical_insight, top_features):
    """Generates a downloadable clinical PDF report."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    
    styles = getSampleStyleSheet()
    title_style = styles['Heading1']
    subtitle_style = styles['Heading2']
    normal_style = styles['Normal']
    
    # Custom styles
    insight_style = ParagraphStyle(
        'Insight',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        textColor=colors.darkblue
    )
    
    elements = []
    
    # Header
    elements.append(Paragraph("Clinical Assessment Report", title_style))
    elements.append(Paragraph(f"Date Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}", normal_style))
    elements.append(Spacer(1, 20))
    
    # Results
    elements.append(Paragraph("1. Diagnostic Result", subtitle_style))
    
    risk_color = colors.green
    if risk_level == "High":
        risk_color = colors.red
    elif risk_level == "Moderate":
        risk_color = colors.orange
        
    elements.append(Paragraph(f"<b>Risk Level:</b> <font color='{risk_color}'>{risk_level}</font>", normal_style))
    elements.append(Paragraph(f"<b>Probability Score:</b> {prob_positive*100:.1f}%", normal_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph("<b>Clinical Insight:</b>", normal_style))
    elements.append(Paragraph(clinical_insight, insight_style))
    elements.append(Spacer(1, 20))
    
    # Top Features
    elements.append(Paragraph("2. Key Contributing Factors", subtitle_style))
    if top_features:
        feature_data = [["Feature", "Impact (SHAP Value)"]]
        for feature, val in top_features:
            impact_dir = "Increases Risk" if val > 0 else "Decreases Risk"
            feature_data.append([feature, f"{abs(val):.3f} ({impact_dir})"])
            
        t = Table(feature_data)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.grey),
            ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0,0), (-1,0), 12),
            ('BACKGROUND', (0,1), (-1,-1), colors.beige),
            ('GRID', (0,0), (-1,-1), 1, colors.black)
        ]))
        elements.append(t)
    else:
        elements.append(Paragraph("Not available.", normal_style))
        
    elements.append(Spacer(1, 20))
    
    # Patient Data
    elements.append(Paragraph("3. Patient Vitals (Input)", subtitle_style))
    input_list = [f"<b>{k}:</b> {v}" for k, v in input_data.items()]
    for item in input_list:
        elements.append(Paragraph(item, normal_style))
        
    doc.build(elements)
    
    buffer.seek(0)
    return buffer
