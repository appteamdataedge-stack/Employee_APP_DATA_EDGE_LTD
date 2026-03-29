# dataedge-employee-App
sample testing by Ruhani
# 🏢 Data Edge Ltd — Employee Management Portal
 
A full-featured internal employee portal built with **Streamlit** and **PostgreSQL (Aiven)**.
 
# Data Edge Employee Portal 🏢
## Features
 
Employee Management System for Data Edge Ltd built with **Streamlit** and **PostgreSQL**.
| Feature | Details |
|---|---|
| **Login / Register** | Employee ID + password, bcrypt hashing |
| **Dashboard** | Profile view/edit, vacation balance, recent activity |
| **Vacation Requests** | Apply, view history, colour-coded status badges |
| **Notifications** | Announcements with unread badges, mark-as-read |
| **Admin Panel** | Approve/reject requests, post announcements, view all employees |
 
## 📋 Features
---
 
### For Employees
- 🔐 Secure Login & Registration
- 👤 View and Edit Personal Profile
- ✈️ Apply for Vacation Leave
- 📊 Track Vacation Balance (20 days/year)
- 🔔 View Company Notifications & Announcements
- 📜 View Vacation Request History
## Project Structure
 
### For HR/Admin
- 👥 View All Employees
- ✅ Approve/Reject Vacation Requests
- 📢 Post Company-wide Notifications
- 📈 View Vacation Statistics
```
dataedge-employee-App/
├── app.py                          # Entry point (Login/Register)
├── requirements.txt
├── .env                            # DB credentials (never commit)
├── .gitignore
├── ca.pem                          # Aiven SSL certificate
├── database/
│   ├── db_config.py                # Connection + query helpers
│   ├── init_db.py                  # Run once to create tables + seed admin
│   └── schema.sql                  # DDL for all tables
├── pages/
│   ├── 1_🏠_Dashboard.py
│   ├── 2_✈️_Vacation_Requests.py
│   ├── 3_🔔_Notifications.py
│   └── 4_👨‍💼_Admin_Panel.py
└── utils/
    ├── auth.py                     # Login, register, session helpers
    └── helpers.py                  # DB query wrappers, UI helpers
```
 
---
 
## 🛠️ Tech Stack
## Quick Start
 
- **Frontend:** Streamlit (Python)
- **Backend:** Python
- **Database:** PostgreSQL (Hosted on Neon/Aiven)
- **Authentication:** Session-based with bcrypt password hashing
- **Data Handling:** Pandas
### 1. Clone & install dependencies
 
```bash
git clone https://github.com/appteamdataedge-stack/dataedge-employee-App.git
cd dataedge-employee-App
pip install -r requirements.txt
```
 
### 2. Configure environment
 
Ensure `.env` exists in the project root with your Aiven credentials:
 
```
DB_HOST=...
DB_PORT=...
DB_USER=...
DB_PASSWORD=...
DB_NAME=...
DB_SSLMODE=require
```
 
## 📦 Installation & Setup
Ensure `ca.pem` (Aiven SSL root certificate) is in the project root.
 
### Prerequisites
- Python 3.8 or higher
- PostgreSQL database (Neon/Aiven account)
- Git
### 3. Initialise the database
 
### 1️⃣ Clone the Repository
```bash
python database/init_db.py
```
 
This creates all tables and seeds the default admin account:
- **Employee ID:** `ADMIN001`
- **Password:** `admin123`
 
> Change the admin password after first login.
 
### 4. Run the app
 
```bash
streamlit run app.py
```
 
Open [http://localhost:8501](http://localhost:8501) in your browser.
 
---
 
## Database Schema
 
```
employees           — staff accounts, roles, vacation balance
vacation_requests   — leave applications with approval workflow
notifications       — company-wide announcements
notification_reads  — per-employee read tracking
```
 
---
 
## Tech Stack
 
- **Frontend:** Streamlit
- **Backend:** Python 3.10+
- **Database:** PostgreSQL via Aiven (SSL)
- **Auth:** bcrypt password hashing
- **DB driver:** psycopg2-binary (raw SQL)
- **Config:** python-dotenv
 
---
 
## Security Notes
 
- `.env` is git-ignored — never commit credentials.
- Passwords are hashed with `bcrypt`.
- All DB connections use SSL (`sslmode=require` + `sslrootcert=ca.pem`).