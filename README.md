# 💰 Finance Backend API (Django + DRF)

## 📌 Overview

This project is a **Finance Management Backend API** built using **Django and Django REST Framework**.
It allows users to manage financial transactions, apply role-based access control, and view dashboard insights.

---

## 🚀 Features Implemented

### ✅ Core Features

* User and Role Management (Admin, Analyst, Viewer)
* Financial Records CRUD (Create, Read, Update, Delete)
* Record Filtering (by date, category, type)
* Dashboard Summary APIs (totals, trends)
* Role-Based Access Control (RBAC)
* Input Validation and Error Handling
* Data Persistence using SQLite

### ⭐ Optional Enhancements

* Pagination for transactions
* Session Authentication
* Clean API structure using ViewSets

---

## 🏗️ Tech Stack

* Backend: Django
* API: Django REST Framework
* Database: SQLite
* Authentication: Session & Basic Auth

---

## 📂 Project Structure

```
finance_backend/
│
├── config/        # Project settings
├── finance/       # Transactions app
├── users/         # Custom user + roles
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```
git clone <https://github.com/Rohithaindukuri/finance-backend>
cd finance_backend
```

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Run Migrations

```
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser

```
python manage.py createsuperuser
```

### 6️⃣ Run Server

```
python manage.py runserver
```

---

## 🔑 API Endpoints

### 📊 Transactions

* GET `/api/transactions/` → List transactions
* POST `/api/transactions/` → Create transaction
* PUT `/api/transactions/{id}/` → Update
* DELETE `/api/transactions/{id}/` → Delete

### 🔍 Filtering Examples

```
/api/transactions/?type=income
/api/transactions/?category=food
/api/transactions/?date=2026-04-05
```

---

### 📈 Dashboard APIs

* `/api/dashboard/summary/`
  → Total income, expense, balance

* `/api/dashboard/category-summary/`
  → Category-wise totals

* `/api/dashboard/monthly-trends/`
  → Monthly financial trends

---

## 🔐 Role-Based Access Control

| Role    | Permissions             |
| ------- | ----------------------- |
| Viewer  | Read-only dashboard     |
| Analyst | View records + insights |
| Admin   | Full CRUD access        |

---

## 📊 Pagination

Enabled using DRF:

```
Page Size: 2
```

Example:

```
/api/transactions/?page=2
```

---

## 🧪 Testing

You can test APIs using:

* Django REST Browser
* Postman

---

## 📌 Notes

* SQLite is used for simplicity
* Roles implemented via custom permission class
* No frontend included (backend-only project)

---

## 📎 Submission Details

* GitHub Repository: `<https://github.com/Rohithaindukuri/finance-backend>`
* API Base URL: `http://127.0.0.1:8000/api/`

---

## 👩‍💻 Author

Rohitha

---

## ⭐ Conclusion

This project demonstrates:

* Backend design
* REST API development
* Role-based security
* Data handling and aggregation

---
