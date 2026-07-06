import io
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_pdf_report(analysis_data, doc_name):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=letter, 
        rightMargin=40, 
        leftMargin=40, 
        topMargin=40, 
        bottomMargin=40
    )
    story = []
    
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'TitleStyle', 
        parent=styles['Heading1'], 
        fontSize=20, 
        textColor=colors.HexColor("#1E3A8A"), 
        spaceAfter=15
    )
    heading_style = ParagraphStyle(
        'HeadingStyle', 
        parent=styles['Heading2'], 
        fontSize=13, 
        textColor=colors.HexColor("#0F172A"), 
        spaceBefore=12, 
        spaceAfter=6
    )
    body_style = styles['BodyText']
    
    story.append(Paragraph("🛡️ GenAudit AI — Formal Security Report", title_style))
    story.append(Paragraph(f"<b>Target Evidence:</b> {doc_name}", body_style))
    story.append(Spacer(1, 12))
    
    score = analysis_data.get('risk_score', 0)
    story.append(Paragraph(f"<b>Security Compliance Score:</b> {score} / 100", heading_style))
    story.append(Spacer(1, 8))
    
    story.append(Paragraph("Executive Summary", heading_style))
    story.append(Paragraph(analysis_data.get('summary', 'No summary provided.'), body_style))
    story.append(Spacer(1, 15))
    
    story.append(Paragraph("Detailed Audit Findings & ISO 27001 Controls", heading_style))
    
    table_headers = [["Finding / Issue Identified", "Severity", "ISO 27001 Code", "Action Items & Recommendations"]]
    
    for item in analysis_data.get('findings', []):
        table_headers.append([
            Paragraph(item.get('issue', 'N/A'), body_style),
            item.get('severity', 'Low'),
            item.get('iso_control', 'N/A'),
            Paragraph(item.get('recommendation', 'No action provided.'), body_style)
        ])
    
    findings_table = Table(table_headers, colWidths=[150, 60, 80, 220])
    findings_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#F8FAFC")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor("#0F172A")),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
    ]))
    
    story.append(findings_table)
    doc.build(story)
    buffer.seek(0)
    return buffer
