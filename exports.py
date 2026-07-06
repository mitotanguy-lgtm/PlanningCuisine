from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from datetime import datetime


DAYS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]


def parse_planning(planning_text):
    planning = {day: {"Midi": [], "Soir": []} for day in DAYS}
    current_day = None
    employees = set()

    for line in planning_text.split("\n"):
        line = line.strip()

        if line in DAYS:
            current_day = line

        elif current_day and line.startswith("Midi :"):
            names = line.replace("Midi :", "").strip()
            planning[current_day]["Midi"] = [n.strip() for n in names.split(",") if n.strip()]
            employees.update(planning[current_day]["Midi"])

        elif current_day and line.startswith("Soir :"):
            names = line.replace("Soir :", "").strip()
            planning[current_day]["Soir"] = [n.strip() for n in names.split(",") if n.strip()]
            employees.update(planning[current_day]["Soir"])

    return planning, sorted(employees)


def employee_status(employee, day_data):
    midi = employee in day_data["Midi"]
    soir = employee in day_data["Soir"]

    if midi and soir:
        return "Journée"
    if midi:
        return "Midi"
    if soir:
        return "Soir"
    return "Repos"


def export_pdf(planning_text, filename="planning_cuisine.pdf"):
    planning, employees = parse_planning(planning_text)

    doc = SimpleDocTemplate(
        filename,
        pagesize=landscape(A4),
        rightMargin=18,
        leftMargin=18,
        topMargin=18,
        bottomMargin=18
    )

    styles = getSampleStyleSheet()

    brand = ParagraphStyle(
        "brand",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=22,
        textColor=colors.HexColor("#B8862B"),
        leading=24,
    )

    subtitle = ParagraphStyle(
        "subtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        textColor=colors.HexColor("#111111"),
    )

    title = ParagraphStyle(
        "title",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=24,
        textColor=colors.HexColor("#111820"),
        alignment=1,
    )

    small = ParagraphStyle(
        "small",
        parent=styles["Normal"],
        fontSize=8,
        textColor=colors.HexColor("#333333"),
        alignment=2,
    )

    elements = []

    header = Table([
        [
            Paragraph("LA CASA LEON<br/><font size='8'>CUISINE MÉDITERRANÉENNE</font>", brand),
            Paragraph("PLANNING CUISINE", title),
            Paragraph(f"Généré le<br/>{datetime.now().strftime('%d/%m/%Y %H:%M')}", small),
        ]
    ], colWidths=[220, 380, 200])

    header.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LINEBELOW", (0, 0), (-1, -1), 1.5, colors.HexColor("#B8862B")),
    ]))

    elements.append(header)
    elements.append(Spacer(1, 18))

    table_data = [["Équipe"] + DAYS]

    for emp in employees:
        row = [emp]
        for day in DAYS:
            row.append(employee_status(emp, planning[day]))
        table_data.append(row)

    table = Table(
        table_data,
        colWidths=[100, 98, 98, 98, 98, 98, 98, 98],
        rowHeights=[34] + [34] * len(employees)
    )

    style = TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#111820")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 10),

        ("BACKGROUND", (0, 1), (0, -1), colors.HexColor("#F2F2F2")),
        ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),

        ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#B8862B")),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
    ])

    for r in range(1, len(table_data)):
        for c in range(1, len(table_data[r])):
            value = table_data[r][c]

            if value == "Repos":
                style.add("BACKGROUND", (c, r), (c, r), colors.HexColor("#111111"))
                style.add("TEXTCOLOR", (c, r), (c, r), colors.white)
                style.add("FONTNAME", (c, r), (c, r), "Helvetica-Bold")

            elif value == "Journée":
                style.add("BACKGROUND", (c, r), (c, r), colors.HexColor("#FFF0C2"))
                style.add("FONTNAME", (c, r), (c, r), "Helvetica-Bold")

            elif value == "Midi":
                style.add("BACKGROUND", (c, r), (c, r), colors.HexColor("#FFFFFF"))

            elif value == "Soir":
                style.add("BACKGROUND", (c, r), (c, r), colors.HexColor("#F7F7F7"))

    table.setStyle(style)
    elements.append(table)
    elements.append(Spacer(1, 16))

    legend = Table([
        ["Légende", "Midi", "Service midi", "Soir", "Service soir", "Journée", "Midi + Soir", "Repos", "Jour repos"]
    ], colWidths=[65, 45, 90, 45, 90, 60, 90, 55, 90])

    legend.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, 0), "Helvetica-Bold"),
        ("TEXTCOLOR", (0, 0), (0, 0), colors.HexColor("#B8862B")),
        ("BACKGROUND", (5, 0), (5, 0), colors.HexColor("#FFF0C2")),
        ("BACKGROUND", (7, 0), (7, 0), colors.HexColor("#111111")),
        ("TEXTCOLOR", (7, 0), (7, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))

    elements.append(legend)
    elements.append(Spacer(1, 14))

    footer = Table([
        ["LA CASA LEON  •  Planning généré automatiquement  •  Merci de signaler toute indisponibilité rapidement"]
    ], colWidths=[800])

    footer.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#111820")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#D4AF37")),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    elements.append(footer)

    doc.build(elements)
    return filename