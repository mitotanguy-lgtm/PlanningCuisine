from exports import export_pdf as create_pdf
def export_pdf(self):
    planning_text = self.zone.get("0.0", "end").strip()

    if planning_text == "":
        return

    file = create_pdf(planning_text)

    self.zone.insert("end", f"\n\nPDF généré : {file}")