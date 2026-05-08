from reportlab.pdfgen import canvas


def generate_pdf(questions):

    file = "exam.pdf"

    c = canvas.Canvas(file)

    y = 800

    for i, q in enumerate(questions):

        c.drawString(
            50,
            y,
            f"{i+1}. {q.question_text}"
        )

        y -= 40

    c.save()

    return file