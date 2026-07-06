import customtkinter as ctk
from database import get_employees, add_employee as db_add_employee


class EmployeesWindow:

    def __init__(self, parent):
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Employés")
        self.window.geometry("450x550")
        self.window.lift()
        self.window.focus_force()

        title = ctk.CTkLabel(
            self.window,
            text="Gestion des employés",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        self.entry = ctk.CTkEntry(
            self.window,
            placeholder_text="Nom employé",
            width=250
        )
        self.entry.pack(pady=10)

        self.add_btn = ctk.CTkButton(
            self.window,
            text="Ajouter",
            command=self.add_employee
        )
        self.add_btn.pack(pady=5)

        self.frame = ctk.CTkFrame(self.window)
        self.frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.refresh_list()

    def refresh_list(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

        employees = get_employees()

        if not employees:
            label = ctk.CTkLabel(
                self.frame,
                text="Aucun employé trouvé",
                font=("Arial", 16)
            )
            label.pack(pady=10)
            return

        for emp in employees:
            label = ctk.CTkLabel(
                self.frame,
                text="👨 " + emp,
                font=("Arial", 16)
            )
            label.pack(pady=5)

    def add_employee(self):
        name = self.entry.get().strip()

        if name == "":
            return

        db_add_employee(name)
        self.entry.delete(0, "end")
        self.refresh_list()