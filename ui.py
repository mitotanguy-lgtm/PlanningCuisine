from exports import export_pdf
from constraints import ConstraintsWindow
from planner import generate_schedule
from employees import EmployeesWindow
import customtkinter as ctk
from tkinter import messagebox


class PlanningApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Planning Cuisine")
        self.root.geometry("900x650")

        titre = ctk.CTkLabel(
            root,
            text="GESTION DES PLANNINGS",
            font=("Arial", 28, "bold")
        )
        titre.pack(pady=30)

        self.btn1 = ctk.CTkButton(
            root,
            text="Générer le planning",
            width=250,
            command=self.generate
        )
        self.btn1.pack(pady=10)

        self.btn2 = ctk.CTkButton(
            root,
            text="Employés",
            width=250,
            command=self.open_employees
        )
        self.btn2.pack(pady=10)

        self.btn3 = ctk.CTkButton(
            root,
            text="Contraintes semaine",
            width=250,
            command=self.open_constraints
        )
        self.btn3.pack(pady=10)

        self.btn4 = ctk.CTkButton(
            root,
            text="Exporter PDF",
            width=250,
            command=self.export_pdf
        )
        self.btn4.pack(pady=10)

        self.zone = ctk.CTkTextbox(root, width=800, height=300)
        self.zone.pack(pady=30)

        self.zone.insert(
            "0.0",
            "Bienvenue dans Planning Cuisine.\n\nLe logiciel est prêt."
        )

    def open_employees(self):
        try:
            EmployeesWindow(self.root)
        except Exception as e:
            messagebox.showerror("Erreur Employés", str(e))

    def generate(self):
        try:
            result = generate_schedule()
            self.zone.delete("0.0", "end")
            self.zone.insert("0.0", result)
        except Exception as e:
            messagebox.showerror("Erreur planning", str(e))

    def open_constraints(self):

        ConstraintsWindow(self.root)

    def export_pdf(self):
        planning_text = self.zone.get("0.0", "end").strip()

        if planning_text == "":
           messagebox.showwarning("Export PDF", "Aucun planning à exporter.")
           return

        from exports import export_pdf as create_pdf

        file = create_pdf(planning_text)

        messagebox.showinfo("Export PDF", f"PDF généré : {file}")