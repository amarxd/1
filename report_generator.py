from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import os

def generate_pdf_report(user_details, facial_image_path, audio_file_path, motion_data):
    os.makedirs('data/reports', exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    pdf_filename = f"data/reports/parkinson_report_{timestamp}.pdf"
    
    doc = SimpleDocTemplate(pdf_filename, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#2c5aa0'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    title = Paragraph("Parkinson's Disease Detection Report", title_style)
    story.append(title)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("Patient Information", heading_style))
    
    patient_data = [
        ['Patient Name:', user_details.get('name', 'N/A')],
        ['Age:', str(user_details.get('age', 'N/A'))],
        ['Gender:', user_details.get('gender', 'N/A')],
        ['Examining Clinician:', user_details.get('doctor', 'N/A')],
        ['Report Date:', user_details.get('timestamp', 'N/A')]
    ]
    
    patient_table = Table(patient_data, colWidths=[2*inch, 4*inch])
    patient_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8f4f8')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    
    story.append(patient_table)
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("Captured Data", heading_style))
    
    if facial_image_path and os.path.exists(facial_image_path):
        story.append(Paragraph("<b>Facial Image Capture:</b>", styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        try:
            img = Image(facial_image_path, width=3*inch, height=2.25*inch)
            story.append(img)
        except:
            story.append(Paragraph(f"Image file: {os.path.basename(facial_image_path)}", styles['Normal']))
    else:
        story.append(Paragraph("<b>Facial Image:</b> Not captured", styles['Normal']))
    
    story.append(Spacer(1, 0.2*inch))
    
    if audio_file_path and os.path.exists(audio_file_path):
        story.append(Paragraph(f"<b>Audio Recording:</b> {os.path.basename(audio_file_path)}", styles['Normal']))
    else:
        story.append(Paragraph("<b>Audio Recording:</b> Not recorded", styles['Normal']))
    
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("Motion Assessment Report", heading_style))
    
    if motion_data:
        motion_items = [[key, value] for key, value in motion_data.items()]
        
        motion_table = Table(motion_items, colWidths=[2.5*inch, 3.5*inch])
        motion_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#fff4e6')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey)
        ]))
        
        story.append(motion_table)
    else:
        story.append(Paragraph("No motion data recorded", styles['Normal']))
    
    story.append(Spacer(1, 0.4*inch))
    
    story.append(Paragraph("Important Notice", heading_style))
    disclaimer_text = """
    <b>Medical Disclaimer:</b> This report is generated from a detection system and is intended 
    for screening purposes only. It should NOT be used as a substitute for professional medical 
    diagnosis. Please consult with a qualified neurologist or healthcare provider for proper 
    medical evaluation and diagnosis. Early detection and professional medical care are crucial 
    for managing Parkinson's Disease effectively.
    """
    story.append(Paragraph(disclaimer_text, styles['Normal']))
    
    story.append(Spacer(1, 0.3*inch))
    
    footer_text = f"<i>Report generated on {datetime.now().strftime('%Y-%m-%d at %H:%M:%S')}</i>"
    story.append(Paragraph(footer_text, styles['Normal']))
    
    doc.build(story)
    
    return pdf_filename
