import tkinter as tk

from database import create_tables
from views.patient_list import PatientList

# -------------------------
# Create database tables
# -------------------------

create_tables()

# -------------------------
# Main App Window
# -------------------------

root = tk.Tk()
root.title("Patient Management System")
root.geometry("800x500")


# -------------------------
# Load main screen
# -------------------------

app = PatientList(root)
app.pack(fill="both", expand=True)


# -------------------------
# Start app
# -------------------------

root.mainloop()
