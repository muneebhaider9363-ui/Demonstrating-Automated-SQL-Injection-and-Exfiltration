import sqlite3
import random
import os
import datetime

# --- CONFIGURATION ---
# Where to save the dummy databases (Default: User's Desktop)
USER_DESKTOP = os.path.join(os.environ['USERPROFILE'], 'Desktop')
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# Dummy Data Pools
NAMES = ["John Smith", "Jane Doe", "Robert Brown", "Emily Davis", "Michael Wilson", 
         "Sarah Miller", "David Moore", "Jennifer Taylor", "James Anderson", "Lisa Thomas"]
CONDITIONS = ["Flu", "Broken Arm", "Hypertension", "Diabetes Checkup", "Migraine", 
              "Covid-19 Test", "Sprained Ankle", "Routine Physical", "Allergic Reaction"]
ROLES = ["Dr. Adams", "Nurse Baker", "Dr. Clark", "Nurse Evans", "Dr. Foster"]
DEPTS = ["Cardiology", "ER", "Pediatrics", "General Practice", "Orthopedics"]

def create_hospital_db(day_name):
    filename = f"Hospital_Records_{day_name}.db"
    filepath = os.path.join(USER_DESKTOP, filename)
    
    # If it exists, delete it first to start fresh
    if os.path.exists(filepath):
        os.remove(filepath)
        
    conn = sqlite3.connect(filepath)
    cursor = conn.cursor()
    
    # 1. Create Tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            condition TEXT,
            ssn_last4 TEXT,
            insurance_provider TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS staff_on_duty (
            badge_id INTEGER PRIMARY KEY,
            name TEXT,
            role TEXT,
            department TEXT,
            shift_start TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            appt_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            time_slot TEXT,
            doctor_assigned TEXT,
            notes TEXT,
            FOREIGN KEY(patient_id) REFERENCES patients(id)
        )
    ''')
    
    # 2. Populate Patients (Random 5-10 per day)
    num_patients = random.randint(5, 10)
    patient_ids = []
    
    for _ in range(num_patients):
        p_name = random.choice(NAMES)
        p_age = random.randint(18, 90)
        p_cond = random.choice(CONDITIONS)
        p_ssn = f"{random.randint(1000,9999)}"
        p_ins = random.choice(["BlueCross", "Aetna", "Medicare", "Private"])
        
        cursor.execute("INSERT INTO patients (name, age, condition, ssn_last4, insurance_provider) VALUES (?, ?, ?, ?, ?)",
                       (p_name, p_age, p_cond, p_ssn, p_ins))
        patient_ids.append(cursor.lastrowid)

    # 3. Populate Staff (Random 3 per day)
    for _ in range(3):
        s_name = random.choice(ROLES)
        s_role = "Physician" if "Dr." in s_name else "Nurse"
        s_dept = random.choice(DEPTS)
        s_shift = "08:00 AM"
        
        cursor.execute("INSERT INTO staff_on_duty (name, role, department, shift_start) VALUES (?, ?, ?, ?)",
                       (s_name, s_role, s_dept, s_shift))

    # 4. Populate Appointments
    start_hour = 9
    for pid in patient_ids:
        time_slot = f"{start_hour}:00 AM"
        doc = random.choice([r for r in ROLES if "Dr." in r])
        note = "Follow-up required" if random.random() > 0.5 else "Routine check"
        
        cursor.execute("INSERT INTO appointments (patient_id, time_slot, doctor_assigned, notes) VALUES (?, ?, ?, ?)",
                       (pid, time_slot, doc, note))
        start_hour += 1
        if start_hour > 12: start_hour = 1

    conn.commit()
    conn.close()
    print(f"[+] Created: {filename} with {num_patients} patient records.")

if __name__ == "__main__":
    print(f"Generating 5 days of hospital data on: {USER_DESKTOP}\n")
    for day in DAYS:
        create_hospital_db(day)
    print("\nDatabase generation complete. You are ready to run Project Ghost.")