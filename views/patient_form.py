import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry

from models import add_patient


class PatientForm(tk.Toplevel):

    def __init__(self, parent, refresh_callback):
        super().__init__(parent)

        self.refresh_callback = refresh_callback

        self.title("Add Patient")
        self.geometry("400x300")
        self.resizable(False, False)

        # ------------------------
        # First Name
        # ------------------------

        tk.Label(self, text="First Name").grid(
            row=1, column=0, padx=10, pady=5, sticky="w"
        )

        self.first_name = tk.Entry(self)
        self.first_name.grid(row=1, column=1, padx=10)

        # ------------------------
        # Last Name
        # ------------------------

        tk.Label(self, text="Last Name").grid(
            row=2, column=0, padx=10, pady=5, sticky="w"
        )

        self.last_name = tk.Entry(self)
        self.last_name.grid(row=2, column=1, padx=10)

        # ------------------------
        # DOB
        # ------------------------

        tk.Label(self, text="DOB").grid(row=3, column=0, padx=10, pady=5, sticky="w")

        self.dob = DateEntry(
            self,
            width=18,
            background="darkblue",
            foreground="white",
            date_pattern="yyyy-mm-dd",
        )
        self.dob.grid(row=3, column=1, padx=10)

        # ------------------------
        # Gender
        # ------------------------

        tk.Label(self, text="Gender").grid(row=4, column=0, padx=10, pady=5, sticky="w")

        self.gender = ttk.Combobox(
            self, values=["Male", "Female", "Other"], state="readonly"
        )

        self.gender.grid(row=4, column=1, padx=10)
        self.gender.current(0)

        # ------------------------
        # Save Button
        # ------------------------

        tk.Button(self, text="Save", width=15, command=self.save_patient).grid(
            row=5, column=0, columnspan=2, pady=20
        )

    # ------------------------
    # Save Patient
    # ------------------------

    def save_patient(self):

        first = self.first_name.get().strip()
        last = self.last_name.get().strip()
        dob = self.dob.get()
        gender = self.gender.get()

        if not first or not last:
            messagebox.showerror("Error", "First Name and Last Name are required.")
            return

        add_patient(first, last, dob, gender)

        messagebox.showinfo("Success", "Patient added successfully.")

        self.refresh_callback()

        self.destroy()
