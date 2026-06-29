import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from dateutil.relativedelta import relativedelta

from models import get_patient, get_careplans, delete_patient
from views.careplan_form import CarePlanForm
from views.careplan_details import CarePlanDetails


class PatientDetails(tk.Toplevel):

    def __init__(self, parent, patient_id, refresh_callback):
        super().__init__(parent)
        
        self.refresh_callback = refresh_callback

        self.patient_id = patient_id

        self.title("Patient Details")
        # self.geometry("650x450")

        patient = get_patient(patient_id)

        # --------------------
        # Patient Information
        # --------------------

        info = tk.Frame(self)
        info.pack(fill="both", padx=15, pady=10)

        tk.Label(
            info,
            text=f"{patient['first_name']} {patient['last_name']}",
            font=("Arial", 16, "bold"),
        ).pack(anchor="w")

        tk.Label(info, text=f"Patient ID: {patient['id']}").pack(anchor="w")

        tk.Label(info, text=f"DOB: {patient['dob']}").pack(anchor="w")

        tk.Label(info, text=f"Gender: {patient['gender']}").pack(anchor="w")

        # --------------------
        # Care Plan List
        # --------------------

        tk.Label(self, text="Care Plans", font=("Arial", 12, "bold")).pack(
            anchor="w", padx=15
        )

        columns = ("careplan_id", "title", "created", "expiry")

        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)

        self.tree.tag_configure("expiring", background="red", foreground="white")

        self.tree.heading("careplan_id", text="Care Plan ID")
        self.tree.heading("title", text="Title")
        self.tree.heading("created", text="Created")
        self.tree.heading("expiry", text="Expiry")

        self.tree.column("careplan_id", width=120)
        self.tree.column("title", width=350)
        self.tree.column("created")
        self.tree.column("expiry")

        self.tree.pack(fill="both", expand=True, padx=15, pady=10)
        self.tree.bind("<Double-1>", self.open_careplan_details)
        self.load_careplans()

        tk.Button(self, text="Add Care Plan", command=self.new_careplan).pack(pady=10)
        
        # -----------------------
        # Delete Button
        # -----------------------
        tk.Button(
            self,
            text="Delete Patient",
            bg="red",
            fg="white",
            command=self.delete_patient,
        ).pack(pady=10)
        
    def load_careplans(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        careplans = get_careplans(self.patient_id)

        today = date.today()
        not_expired = today + relativedelta(months=1)

        for cp in careplans:
            tag = ""

            expiry = date.fromisoformat(cp["expiry"])

            if expiry <= not_expired:
                tag = "expiring"
            else:
                tag = ""

            self.tree.insert(
                "",
                tk.END,
                values=(cp["id"], cp["title"], cp["created"], cp["expiry"]),
                tags=(tag,) if tag else (),
            )

    def new_careplan(self):

        patient = get_patient(self.patient_id)

        form = CarePlanForm(
            self, self.patient_id, f"{patient['first_name']} {patient['last_name']}"
        )

        self.wait_window(form)

        self.load_careplans()

    def open_careplan_details(self, event):

        selected = self.tree.selection()

        if not selected:
            return

        item = self.tree.item(selected[0])["values"]
        careplan_id = item[0]

        CarePlanDetails(self, careplan_id, self.load_careplans)

    def delete_patient(self):

        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this patient?"
        )

        if not confirm:
            return

        delete_patient(self.patient_id)

        messagebox.showinfo("Deleted", "Care plan deleted successfully.")

        # refresh parent list
        self.refresh_callback()

        self.destroy()