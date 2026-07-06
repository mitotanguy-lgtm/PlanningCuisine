import customtkinter as ctk

from database import create_tables, insert_default_employees
from ui import PlanningApp

create_tables()
insert_default_employees()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
app = PlanningApp(root)
root.mainloop()