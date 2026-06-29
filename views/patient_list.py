import tkinter as tk
from tkinter import ttk, messagebox

from models import get_patients
from views.patient_form import PatientForm
from views.careplan_form import CarePlanForm
from views.patient_details import PatientDetails


class PatientList(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        self.pack(fill="both", expand=True)

        # ------------------------
        # Title
        # ------------------------

        tk.Label(self, text="Patient Management", font=("Arial", 16, "bold")).pack(
            pady=10
        )

        # ------------------------
        # Table
        # ------------------------

        columns = ("patient_id", "first_name", "last_name", "dob", "gender")

        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=12)

        self.tree.heading("patient_id", text="Patient ID")
        self.tree.heading("first_name", text="First Name")
        self.tree.heading("last_name", text="Last Name")
        self.tree.heading("dob", text="DOB")
        self.tree.heading("gender", text="Gender")

        self.tree.column("patient_id", width=90)
        self.tree.column("first_name", width=120)
        self.tree.column("last_name", width=120)
        self.tree.column("dob", width=100)
        self.tree.column("gender", width=80)

        self.tree.bind("<Double-1>", self.open_patient_details)

        self.tree.pack(fill="both", expand=True, padx=10)

        # ------------------------
        # Buttons
        # ------------------------

        button_frame = tk.Frame(self)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame, text="Add Patient", width=15, command=self.open_patient_form
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Assign Care Plan",
            width=15,
            command=self.open_careplan_form,
        ).grid(row=0, column=1, padx=5)

        self.load_patients()

    # ------------------------
    # Load Patients
    # ------------------------

    def load_patients(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        patients = get_patients()

        for patient in patients:
            self.tree.insert(
                "",
                tk.END,
                values=(
                    patient["id"],
                    patient["first_name"],
                    patient["last_name"],
                    patient["dob"],
                    patient["gender"],
                ),
            )

    # ------------------------
    # Open Patient Form
    # ------------------------

    def open_patient_form(self):
        PatientForm(self, self.load_patients)

    # ------------------------
    # Open Care Plan Form
    # ------------------------

    def open_careplan_form(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("No Patient", "Please select a patient first.")
            return

        patient = self.tree.item(selected[0])["values"]

        print(patient)

        patient_name = f"{patient[1]} {patient[2]}"

        CarePlanForm(self, patient_id, patient_name)

    def open_patient_details(self, event):

        selected = self.tree.selection()

        if not selected:
            return

        patient = self.tree.item(selected[0])["values"]

        PatientDetails(self, patient[0], self.load_patients)  # id
