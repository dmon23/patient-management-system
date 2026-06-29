import tkinter as tk

from tkinter import messagebox
from models import get_careplan_by_id, delete_careplan


class CarePlanDetails(tk.Toplevel):

    def __init__(self, parent, careplan_id, refresh_callback):
        super().__init__(parent)

        self.title("Care Plan Details")
        self.geometry("450x350")

        self.careplan_id = careplan_id
        self.refresh_callback = refresh_callback

        cp = get_careplan_by_id(careplan_id)

        # -------------------
        # Info display
        # -------------------

        tk.Label(
            self, text=f"Care Plan ID: {cp['id']}", font=("Arial", 12, "bold")
        ).pack(anchor="w", padx=15, pady=10)

        # tk.Label(self, text=f"Patient ID: {cp['patient_id']}").pack(anchor="w", padx=15)
        tk.Label(self, text=f"Title: {cp['title']}").pack(anchor="w", padx=15, pady=5)
        tk.Label(self, text=f"Created: {cp['created']}").pack(
            anchor="w", padx=15, pady=5
        )
        tk.Label(self, text=f"Expiry: {cp['expiry']}").pack(anchor="w", padx=15, pady=5)
        tk.Label(self, text="Goal:", font=("Arial", 10, "bold")).pack(
            anchor="w", padx=15, pady=(10, 0)
        )

        tk.Message(self, text=cp["goal"], width=400).pack(anchor="w", padx=15, pady=5)

        # -----------------------
        # Delete Button
        # -----------------------
        tk.Button(
            self,
            text="Delete Care Plan",
            bg="red",
            fg="white",
            command=self.delete_careplan,
        ).pack(pady=15)


    def delete_careplan(self):

        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this care plan?"
        )

        if not confirm:
            return

        delete_careplan(self.careplan_id)

        messagebox.showinfo("Deleted", "Care plan deleted successfully.")

        # refresh parent list
        self.refresh_callback()

        self.destroy()
