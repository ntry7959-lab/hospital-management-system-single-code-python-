Simple Hospital Security System (Python)

A secure and beginner-friendly hospital/clinic management system implemented in Python.
This project demonstrates authentication, data protection, access control, and safety management concepts for academic and learning purposes.

📌 Project Overview

This system is designed for a small hospital or clinic to securely manage:

Staff login and authentication

Patient records with encrypted medical notes

Medicine access control

Fire safety alert simulation

The project fulfills Cyber Security / Information Security coursework requirements.

🔐 Key Security Features

✅ Staff Authentication

Passwords stored using SHA-256 hashing

✅ Patient Data Protection

Sensitive notes encrypted using Fernet encryption

✅ Access Control

Only authenticated staff can access system features

✅ Fire & Safety Monitoring

Threshold-based fire alert simulation

✅ Secure Database

SQLite database for structured data storage

🛠 Technologies Used

Python 3.10+

SQLite3 – Database

hashlib – Password hashing

cryptography (Fernet) – Data encryption

getpass – Hidden password input

📂 Project Structure
simple_hospital_system/
│
├── simple_hospital_system.py
├── hospital.db        # Auto-created on first run
├── README.md

👥 Pre-Filled Staff Login Details
Staff ID	Name	Password
1	Dr. Ali	ali123
2	Nurse Sara	sara123
3	Admin Khan	admin123
▶ How to Run the Project
1️⃣ Install Required Library
pip install cryptography

2️⃣ Delete Old Database (Important)

If hospital.db already exists, delete it once to avoid schema errors.

3️⃣ Run the Program
python simple_hospital_system.py

📋 System Menu Options
1. Add Patient Record
2. View Patient Record
3. Access Medicine Storage
4. Fire Safety Check
5. Exit

🔬 Security Testing Performed

❌ Unauthorized login attempts blocked

🔐 Encrypted patient notes unreadable without key

🔥 Fire alerts triggered on threshold breach

🔒 Passwords never stored in plain text

📜 Security Policies Implemented
🔐 Access Control Policy

Only authorized staff can log in

Password hashing used for authentication

🛡 Patient Data Protection Policy

Sensitive medical data encrypted

Secure database storage

🚨 Safety Management Policy

Fire detection using threshold logic

Emergency alerts for unsafe conditions

📊 System Evaluation
✔ Strengths

Simple and secure design

Lightweight and fast

Beginner-friendly code

Suitable for academic submissions

❌ Limitations

No biometric authentication

No real hardware sensors

No role-based permissions

🚀 Future Improvements

Add role-based access (Doctor / Nurse / Admin)

Integrate biometric authentication

Connect real fire & safety sensors

Secure encryption key storage

Add GUI interface

🎓 Academic Use

This project is ideal for:

Cyber Security assignments

Information Security labs

Python security projects

University-level coursework

📄 License

This project is for educational purposes only.
Free to use, modify, and learn from.

🙌 Author

Student Project – Cyber Security
Developed using Python 🐍
