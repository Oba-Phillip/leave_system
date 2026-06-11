# Employee Leave Management System (Django)

A web-based Leave Management System built using Django that allows employees to apply for leave and HR/admin to approve or reject requests.

---

## 🚀 Features

### 👨‍💼 Employee

- Register and login
- Apply for leave
- Choose leave type (dropdown)
- Add custom reason if "Other"
- View leave history (Pending / Approved / Rejected)

### 🧑‍💼 HR/Admin

- View all leave requests
- Approve or reject leave
- Track employee leave status

### 📊 Dashboard

- Total leaves count
- Pending leaves count
- User-specific statistics

### 📅 Calendar View

- FullCalendar integration
- Displays approved leaves
- Visual monthly schedule

---

## 🛠 Tech Stack

- Python 3.x
- Django 6.x
- SQLite3
- HTML, CSS
- JavaScript (FullCalendar.js)

---

## 📂 Project Structure

leave_system/
│
├── config/ # Django project settings
├── leave/ # Main app
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ ├── urls.py
│ └── templates/
│
├── db.sqlite3
├── manage.py
└── README.md

---

## ⚙️ Installation & Setup

### 1. Clone repository

```bash
git clone https://github.com/your-username/leave-system.git
cd leave-system
2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install dependencies
pip install django
4. Run migrations
python manage.py makemigrations
python manage.py migrate
5. Create admin user
python manage.py createsuperuser
6. Run server
python manage.py runserver
📌 URLs
Page URL
Dashboard /dashboard/
Apply Leave /apply/
My Leaves /my-leaves/
HR Dashboard /hr/
Calendar /calendar/
📅 Calendar Feature
Shows approved leave requests only
Uses FullCalendar.js
Events loaded dynamically from Django API
🔐 Authentication Flow
User registers
User logs in
User applies for leave
HR approves/rejects
Calendar updates automatically
🧠 Key Learning Outcomes
Django CRUD operations
Authentication system
Model relationships
REST-like JSON endpoints
Frontend + backend integration
🚀 Future Improvements
Email notifications
Leave balance system
Department-based HR roles
PostgreSQL deployment
Docker support
👨‍💻 Author

Built by: Your Name


---

# ✅ 📌 3. IMPORTANT (WHY YOUR SYSTEM BROKE EARLIER)

Your earlier issues came from:

### ❌ Multiple conflicting code versions
You had:
- duplicate models
- duplicate views
- mixed `reason`, `reason_choice`, `custom_reason`

👉 That is why:
- My Leaves = empty
- Calendar = empty
- Dashboard counts wrong

---

# ✅ 📌 4. FINAL CLEAN RULE (VERY IMPORTANT)

You must keep ONLY:

### ✔ One model:
```python
reason_choice
custom_reason
start_date
end_date
status
employee
✔ One view per function (no duplicates)
✔ One template per page
