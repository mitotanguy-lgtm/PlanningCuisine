import customtkinter as ctk
from database import connect


class ConstraintsWindow:
    def clear_requests(self):
        conn = connect()
        cur = conn.cursor()
        cur.execute("DELETE FROM requests WHERE week=1")
        conn.commit()
        conn.close()
    def clear_requests(self):
        conn = connect()
        cur = conn.cursor()
        cur.execute("DELETE FROM requests WHERE week=1")
        conn.commit()
        conn.close()
        self.window.destroy()

    def __init__(self, parent):

        self.window = ctk.CTkToplevel(parent)

        self.window.title("Contraintes semaine")

        self.window.geometry("550x500")

        # ------------------------
        # Employé
        # ------------------------

        ctk.CTkLabel(
            self.window,
            text="Employé"
        ).pack(pady=5)

        self.employee = ctk.CTkComboBox(
            self.window,
            values=[
                "Kevin",
                "Fabien",
                "Neb",
                "Zino",
                "Mattheo",
                "Jennifer",
                "Stephane",
                "Mimi"
            ]
        )

        self.employee.pack()

        # ------------------------
        # Jour
        # ------------------------

        ctk.CTkLabel(
            self.window,
            text="Jour"
        ).pack(pady=5)

        self.day = ctk.CTkComboBox(
            self.window,
            values=[
                "Lundi",
                "Mardi",
                "Mercredi",
                "Jeudi",
                "Vendredi",
                "Samedi",
                "Dimanche"
            ]
        )

        self.day.pack()

        # ------------------------
        # Service
        # ------------------------

        ctk.CTkLabel(
            self.window,
            text="Service"
        ).pack(pady=5)

        self.shift = ctk.CTkComboBox(
            self.window,
            values=[
                "Midi",
                "Soir"
            ]
        )

        self.shift.pack()

        # ------------------------
        # Type
        # ------------------------

        ctk.CTkLabel(
            self.window,
            text="Type"
        ).pack(pady=5)

        self.type = ctk.CTkComboBox(
            self.window,
            values=[
                "OFF",
                "ON"
            ]
        )

        self.type.pack()

        # ------------------------

        ctk.CTkButton(
            self.window,
            text="Ajouter",
            command=self.save
        ).pack(pady=20)
        ctk.CTkButton(
    self.window,
    text="Vider les contraintes semaine",
    command=self.clear_requests
).pack(pady=10)
    def save(self):

        conn = connect()

        cur = conn.cursor()

        cur.execute("""

        INSERT INTO requests
        (week, employee, day, shift, request_type)

        VALUES

        (1, ?, ?, ?, ?)

        """,

        (

            self.employee.get(),

            self.day.get(),

            self.shift.get(),

            self.type.get()

        ))

        conn.commit()

        conn.close()
        fixed_off = [
            ("Kevin", "Vendredi", "Soir"),
            ("Kevin", "Samedi", "Midi"),
            ("Kevin", "Samedi", "Soir"),
            ("Kevin", "Dimanche", "Midi"),
            ("Kevin", "Dimanche", "Soir"),
            ("Fabien", "Lundi", "Midi"),
            ("Fabien", "Lundi", "Soir"),
            ("Fabien", "Mardi", "Midi"),
            ("Fabien", "Mardi", "Soir"),
            ("Fabien", "Vendredi", "Midi"),
]

        if (
           self.employee.get(),
           self.day.get(),
           self.shift.get()
        ) in fixed_off and self.type.get() == "ON":
           return

        self.window.destroy()
        ctk.CTkButton(
    self.window,
    text="Vider les contraintes semaine",
    command=self.clear_requests
).pack(pady=10)