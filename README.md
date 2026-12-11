# University Management System

A command-line system for running university operations, written in Python with plain text files for storage. Group assignment for CT108-3-1-PYP Programming with Python.

## Roles

| Role | Can do |
|---|---|
| Administrator | Add courses, manage students and lecturers, generate reports |
| Lecturer | View modules, record and update grades, track attendance |
| Student | View modules, grades and attendance; enrol and un-enrol |
| Registrar | Register students, update records, manage enrolments, issue transcripts |
| Accountant | Record fees, update payments, issue receipts, view summaries |

## Run it

Requires Python 3. No extra packages.

```bash
python main.py
```

Run it from the project folder, because the program opens its data files from the current directory. It writes changes back to those files.

## Demo logins

All names, numbers and passwords in this repository are sample data.

| Role | Username | Password |
|---|---|---|
| Administrator | `admin1` | `AdminKey@5678` |
| Lecturer | `lect_l001` | `l001_Secure` |
| Student | `user_tp001` | `Tp001_pass` |
| Registrar | `registrar1` | `SecurePass#4921` |
| Accountant | `accountant1` | `StrongPass#8742` |

## Known issues

- Registering a new student (Registrar, option 1) keeps asking for the name instead of continuing.
- Typing text where a menu expects a number stops the program.
- Passwords are stored as plain text, so this is for learning only.

## Team

- Abdelrahman Aly Elsayed Abdelfattah Abdelwareth Nassar
- Abdelrahman Ibrahim Mohamed Khairat Ibrahim Saleh
- Maia Mohamed Ahmed Taha Elbanna
- Omar Ali Abdalla Ali Misbah
- Osama Saber Khalaf Abdelrahman
