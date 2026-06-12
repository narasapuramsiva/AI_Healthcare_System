from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_patient_report():

    pdf = SimpleDocTemplate(
        "reports/patient_report.pdf"
    )

    styles = getSampleStyleSheet()

    content = [
        Paragraph(
            "Patient Healthcare Report",
            styles["Title"]
        ),

        Spacer(1, 12),

        Paragraph(
            "Patient Name: John Doe",
            styles["BodyText"]
        ),

        Paragraph(
            "Age: 45",
            styles["BodyText"]
        ),

        Paragraph(
            "Disease Risk: Low",
            styles["BodyText"]
        )
    ]

    pdf.build(content)

    return "reports/patient_report.pdf"