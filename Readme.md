# Student Management System (FastAPI)

## 📌 Project Overview
This project is a simple Student Management System built using **FastAPI**.
It supports basic CRUD operations such as creating, viewing, and deleting students.
A minimal frontend is included to interact with the API.

---

## 🛠 Tech Stack
- Backend: FastAPI
- Validation: Pydantic (v2)
- Frontend: HTML, CSS, JavaScript
- Server: Uvicorn
- Language: Python 3.12

---

## 📂 Project Structure
Smart.io/
│
├── app/
│ ├── main.py
│ ├── api/
│ │ └── student_routes.py
│ ├── schemas/
│ │ └── student.py
│ ├── core/
│ │ ├── database.py
│ │ └── config.py
│
├── frontend/
│ ├── index.html
│ ├── style.css
│ └── script.js
│
├── tests/
│ └── test_students.py
│
├── .env.example
├── requirements.txt
└── README.md