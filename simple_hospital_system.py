import sqlite3
import hashlib
from cryptography.fernet import Fernet
import random
import getpass

# -----------------------------
# Utilities
# -----------------------------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def generate_key():
    return Fernet.generate_key()

def encrypt(text, key):
    return Fernet(key).encrypt(text.encode())

def decrypt(cipher, key):
    return Fernet(key).decrypt(cipher).decode()

# -----------------------------
# Database Setup
# -----------------------------
def setup_db():
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    # Create staff table
    c.execute('''CREATE TABLE IF NOT EXISTS staff(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        password TEXT
    )''')

    # Create patients table
    c.execute('''CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        diagnosis TEXT,
        notes BLOB
    )''')

    conn.commit()
    conn.close()

# -----------------------------
# Prefill Staff (LOGIN USERS)
# -----------------------------
def prefill_staff():
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM staff")
    if c.fetchone()[0] == 0:
        staff = [
            ("Dr. Ali", hash_password("ali123")),
            ("Nurse Sara", hash_password("sara123")),
            ("Admin Khan", hash_password("admin123"))
        ]
        c.executemany(
            "INSERT INTO staff(name, password) VALUES (?, ?)", staff
        )
        print("✅ Staff accounts created")

    conn.commit()
    conn.close()

# -----------------------------
# Staff Login
# -----------------------------
def login():
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    staff_id = input("Enter Staff ID: ")
    password = getpass.getpass("Enter Password: ")

    c.execute("SELECT name, password FROM staff WHERE id=?", (staff_id,))
    user = c.fetchone()
    conn.close()

    if user and hash_password(password) == user[1]:
        print(f"✅ Welcome {user[0]}")
        return True
    else:
        print("❌ Login failed!")
        return False

def add_patient(key):
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    name = input("Patient Name: ")
    diagnosis = input("Diagnosis: ")
    notes = input("Sensitive Notes: ")

    c.execute(
        "INSERT INTO patients(name, diagnosis, notes) VALUES (?, ?, ?)",
        (name, diagnosis, encrypt(notes, key))
    )

    conn.commit()
    conn.close()
    print("✅ Patient added successfully")

def view_patient(key):
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    pid = input("Enter Patient ID: ")
    c.execute("SELECT name, diagnosis, notes FROM patients WHERE id=?", (pid,))
    patient = c.fetchone()
    conn.close()

    if patient:
        print("\nName:", patient[0])
        print("Diagnosis:", patient[1])
        print("Notes:", decrypt(patient[2], key))
    else:
        print("❌ Patient not found")
def medicine_access():
    med = input("Enter medicine name: ")
    print(f"✅ Access granted to medicine: {med}")

def fire_alert():
    if random.randint(0, 100) > 80:
        print("🔥 FIRE ALERT! EVACUATE!")
    else:
        print("✅ All safe")

def main():
    setup_db()
    prefill_staff()
    key = generate_key()

    print("\n=== Secure Hospital System ===")

    if not login():
        return

    while True:
        print("\n1. Add Patient")
        print("2. View Patient")
        print("3. Access Medicine")
        print("4. Fire Alert Check")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_patient(key)
        elif choice == '2':
            view_patient(key)
        elif choice == '3':
            medicine_access()
        elif choice == '4':
            fire_alert()
        elif choice == '5':
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()
