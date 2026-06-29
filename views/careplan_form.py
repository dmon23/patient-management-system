import tkinter as tk
from tkinter import messagebox
from tkcalendar import DateEntry

from models import add_careplan


class CarePlanForm(tk.Toplevel):

    def __init__(self, parent, patient_id, patient_name):
        super().__init__(parent)

        self.patient_id = patient_id
        
        self.title("Assign Care Plan")
        self.geometry("450x450")
        self.resizable(False, False)

        # -----------------------
        # Patient
        # -----------------------

        tk.Label(self, text="Patient").grid(
            row=1, column=0, padx=10, pady=10, sticky="w"
        )

        tk.Label(self, text=f"{patient_id} - {patient_name}").grid(
            row=1, column=1, sticky="w"
        )

        # -----------------------
        # Title
        # -----------------------

        tk.Label(self, text="Title").grid(row=2, column=0, padx=10, pady=10, sticky="w")

        self.title_entry = tk.Entry(self, width=35)
        self.title_entry.grid(row=2, column=1, padx=10)

        # -----------------------
        # Goal
        # -----------------------

        tk.Label(self, text="Goal").grid(row=3, column=0, padx=10, pady=10, sticky="nw")

        self.goal = tk.Text(self, width=35, height=6)

        self.goal.grid(row=3, column=1, padx=10)
        
        
        # Created
        tk.Label(self, text="Created").grid(row=4, column=0, padx=10, pady=5, sticky="w")

        self.created = DateEntry(
            self,
            width=18,
            background="darkblue",
            foreground="white",
            date_pattern="yyyy-mm-dd",
        )
        self.created.grid(row=4, column=1, padx=10)

        # Expiry
        tk.Label(self, text="Expiry").grid(row=5, column=0, padx=10, pady=5, sticky="w")

        self.expiry = DateEntry(
            self,
            width=18,
            background="darkblue",
            foreground="white",
            date_pattern="yyyy-mm-dd",
        )
        self.expiry.grid(row=5, column=1, padx=10)

        # -----------------------
        # Save Button
        # -----------------------

        tk.Button(self, text="Save", width=15, command=self.save_careplan).grid(
            row=6, column=0, columnspan=2, pady=20
        )

    # -----------------------
    # Save
    # -----------------------

    def save_careplan(self):

        title = self.title_entry.get().strip()
        goal = self.goal.get("1.0", tk.END).strip()
        expiry = self.expiry.get()
        created = self.created.get()

        if title == "":
            messagebox.showerror("Error", "Please enter a care plan title.")
            return

        add_careplan(self.patient_id, title, goal, expiry, created)

        messagebox.showinfo("Success", "Care Plan saved successfully.")

        self.destroy()
