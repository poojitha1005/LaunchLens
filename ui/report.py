from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO


def generate_pdf(project_name, score, probability, result):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>LaunchLens Project Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Project Name:</b> {project_name}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Overall Score:</b> {score['overall_score']}/10", styles["BodyText"]))

    story.append(Paragraph(f"<b>Grade:</b> {score['grade']}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Success Probability:</b> {probability}%", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Problem Validation</b>", styles["Heading2"]))
    story.append(Paragraph(result["problem_validation"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Target Users</b>", styles["Heading2"]))
    story.append(Paragraph(result["target_users"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Competitors</b>", styles["Heading2"]))
    story.append(Paragraph(result["competitors"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Strengths</b>", styles["Heading2"]))
    story.append(Paragraph(result["strengths"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Weaknesses</b>", styles["Heading2"]))
    story.append(Paragraph(result["weaknesses"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Opportunities</b>", styles["Heading2"]))
    story.append(Paragraph(result["opportunities"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Threats</b>", styles["Heading2"]))
    story.append(Paragraph(result["threats"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Risks</b>", styles["Heading2"]))
    story.append(Paragraph(result["risks"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>Future Scope</b>", styles["Heading2"]))
    story.append(Paragraph(result["future_scope"], styles["BodyText"]))

    story.append(Paragraph("<br/><b>MVP Features</b>", styles["Heading2"]))

    for feature in result["mvp_features"]:
        story.append(Paragraph("• " + feature, styles["BodyText"]))

    doc.build(story)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf