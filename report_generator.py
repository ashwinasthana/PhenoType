"""
PDF report generator for phenotype analysis results.
"""
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import cv2
import os


class ReportGenerator:
    """Generates professional biometric phenotype analysis reports."""
    
    def __init__(self):
        """Initialize report generator."""
        self.styles = getSampleStyleSheet()
        self._create_custom_styles()
    
    def _create_custom_styles(self):
        """Create custom paragraph styles."""
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#00FFFF'),
            spaceAfter=30,
            alignment=TA_CENTER
        ))
        
        self.styles.add(ParagraphStyle(
            name='CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#00FFFF'),
            spaceAfter=12
        ))
    
    def generate_report(self, traits, probabilities, frame, output_path='phenotype_report.pdf'):
        """Generate complete phenotype analysis report."""
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        story = []
        
        # Header
        title = Paragraph("PHENOTYPE", self.styles['CustomTitle'])
        story.append(title)
        
        subtitle = Paragraph("Facial Phenotype Analysis Report", self.styles['Heading2'])
        story.append(subtitle)
        story.append(Spacer(1, 0.2*inch))
        
        # Metadata
        date_text = f"<b>Report Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        story.append(Paragraph(date_text, self.styles['Normal']))
        story.append(Paragraph("<b>Developer:</b> Ashwin Asthana", self.styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Subject snapshot
        if frame is not None:
            temp_img = 'temp_snapshot.jpg'
            cv2.imwrite(temp_img, frame)
            img = Image(temp_img, width=3*inch, height=2.25*inch)
            story.append(img)
            story.append(Spacer(1, 0.2*inch))
            if os.path.exists(temp_img):
                os.remove(temp_img)
        
        # Trait Analysis Table
        story.append(Paragraph("Phenotype Trait Analysis", self.styles['CustomHeading']))
        
        trait_data = [['Trait', 'Measurement']]
        if traits:
            trait_data.append(['Eye Color', traits.get('eye_color', 'N/A').upper()])
            trait_data.append(['Skin Tone', traits.get('skin_tone', 'N/A').upper()])
            trait_data.append(['Face Shape', traits.get('face_shape', 'N/A').upper()])
            trait_data.append(['Nose Width Ratio', f"{traits.get('nose_width_ratio', 0):.3f}"])
            trait_data.append(['Nose Length Ratio', f"{traits.get('nose_length_ratio', 0):.3f}"])
            trait_data.append(['Lip Fullness', f"{traits.get('lip_fullness', 0):.3f}"])
            trait_data.append(['Eye Aspect Ratio', f"{traits.get('eye_aspect_ratio', 0):.3f}"])
        
        trait_table = Table(trait_data, colWidths=[3*inch, 2*inch])
        trait_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#00FFFF')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey)
        ]))
        story.append(trait_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Probability Distribution
        story.append(Paragraph("Geo-Trait Probability Distribution", self.styles['CustomHeading']))
        
        prob_data = [['Region', 'Probability']]
        if probabilities:
            for region, prob in list(probabilities.items())[:7]:
                prob_data.append([region, f"{prob:.1f}%"])
        
        prob_table = Table(prob_data, colWidths=[3*inch, 2*inch])
        prob_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#00FFFF')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey)
        ]))
        story.append(prob_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Interpretation
        story.append(Paragraph("Automated Phenotype Interpretation", self.styles['CustomHeading']))
        interpretation = self._generate_interpretation(traits, probabilities)
        story.append(Paragraph(interpretation, self.styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Disclaimer
        story.append(Paragraph("Ethical Disclaimer", self.styles['CustomHeading']))
        disclaimer = ("This report presents a visual phenotype probability estimate based solely on "
                     "observable facial traits. This is NOT a genetic ancestry test, DNA analysis tool, "
                     "or race/ethnicity detector. DNA testing is required for biological lineage analysis.")
        story.append(Paragraph(disclaimer, self.styles['Normal']))
        story.append(Spacer(1, 0.5*inch))
        
        # Footer
        footer = Paragraph(
            "PhenoType — Developed by Ashwin Asthana<br/>© 2025 All Rights Reserved",
            self.styles['Normal']
        )
        story.append(footer)
        
        # Build PDF
        doc.build(story)
        return output_path
    
    def _generate_interpretation(self, traits, probabilities):
        """Generate automated interpretation text."""
        if not traits or not probabilities:
            return "Insufficient data for interpretation."
        
        top_region = list(probabilities.keys())[0] if probabilities else "Unknown"
        top_prob = list(probabilities.values())[0] if probabilities else 0
        
        interpretation = (
            f"The subject exhibits phenotype traits with highest probability match to {top_region} "
            f"({top_prob:.1f}%). Key observable features include {traits.get('eye_color', 'unknown')} eyes, "
            f"{traits.get('skin_tone', 'unknown')} skin tone, and {traits.get('face_shape', 'unknown')} face shape. "
            f"Geometric analysis reveals nose width ratio of {traits.get('nose_width_ratio', 0):.3f} and "
            f"lip fullness index of {traits.get('lip_fullness', 0):.3f}. These measurements are compared against "
            f"regional phenotype distribution datasets to generate probabilistic estimates."
        )
        
        return interpretation
