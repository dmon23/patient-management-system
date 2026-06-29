from database import get_connection

# ----------------------------
# Patient Functions
# ----------------------------


def add_patient(first_name, last_name, dob, gender):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO patients
        (first_name, last_name, dob, gender)
        VALUES (?, ?, ?, ?)
    """,
        (first_name, last_name, dob, gender),
    )

    conn.commit()
    conn.close()


def get_patients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
        ORDER BY last_name
    """)

    patients = cursor.fetchall()

    conn.close()

    return patients


# ----------------------------
# Care Plan Functions
# ----------------------------


def add_careplan(patient_id, title, goal, expiry, created):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO careplans
        (patient_id, title, goal, expiry, created)
        VALUES (?, ?, ?, ?, ?)
    """,
        (patient_id, title, goal, expiry, created),
    )

    conn.commit()
    conn.close()


def get_careplans(patient_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM careplans
        WHERE patient_id = ?
        ORDER BY id
    """,
        (patient_id,),
    )

    careplans = cursor.fetchall()

    conn.close()

    return careplans


def get_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM patients
        WHERE id = ?
    """,
        (patient_id,),
    )

    patient = cursor.fetchone()

    conn.close()

    return patient


def get_careplan_by_id(careplan_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM careplans
        WHERE id = ?
    """,
        (careplan_id,),
    )

    careplan = cursor.fetchone()

    conn.close()

    return careplan


def delete_careplan(careplan_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM careplans
        WHERE id = ?
    """,
        (careplan_id,),
    )

    conn.commit()
    conn.close()
    
def delete_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM patients
        WHERE id = ?
    """,
        (patient_id,),
    )

    conn.commit()
    conn.close()
