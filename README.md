# Smart Expense Splitter (FastAPI)

Smart Expense Splitter is a backend API built with **FastAPI** that helps users track shared expenses in groups and automatically calculate optimized settlements.

Instead of manually calculating who owes whom, the system calculates balances and minimizes the number of transactions required to settle debts.

---

## 🚀 Features

- User Authentication with JWT
- Email OTP Verification
- Group Creation and Management
- Add / Update / Delete Expenses
- Multiple Expense Split Types
  - Equal Split
  - Exact Split
  - Percentage Split
- Automatic Balance Calculation
- Debt Simplification using **Min Cash Flow Algorithm**
- Expense Comment System
- Swagger API Documentation

---

## 🛠 Tech Stack

Backend Framework: **FastAPI**

Database: **PostgreSQL**

ORM: **SQLAlchemy**

Authentication: **JWT (python-jose)**

Password Hashing: **bcrypt / passlib**

Email Service: **SMTP**

API Documentation: **Swagger UI**

---

## 📂 Project Structure

app/
│
├── main.py
├── database.py
│
├── models
│ ├── user.py
│ ├── group.py
│ ├── expense.py
│ ├── comment.py
│ └── otp.py
│
├── schemas
│
├── routers
│ ├── auth.py
│ ├── groups.py
│ ├── expenses.py
│ └── comments.py
│
├── services
│
└── utils
├── jwt_handler.py
├── password.py
└── otp_generator.py


---

## 🔐 Authentication Flow

1. User Signup
2. OTP sent to email
3. OTP verification
4. User login
5. JWT token generated
6. Token used for protected API access

---

## 💰 Expense Settlement Algorithm

The system uses a **Min Cash Flow Algorithm** to reduce the number of transactions required to settle balances.

Example:

Initial Debts

A owes B ₹500
A owes C ₹300
C owes B ₹200

Optimized Settlement


A → B ₹600
A → C ₹200


---

## ⚙️ Environment Variables

Create a `.env` file in the project root.


DATABASE_URL=postgresql://postgres:password@localhost/expense_db

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

OTP_EXPIRE_MINUTES=5

SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_email@gmail.com

SMTP_PASSWORD=your_app_password


---

## ▶️ Run the Project

### 1 Install dependencies


pip install -r requirements.txt


### 2 Start FastAPI server


uvicorn app.main:app --reload


Server runs on:


http://127.0.0.1:8000


---

## 📖 API Documentation

Swagger UI:


http://127.0.0.1:8000/docs


ReDoc:


http://127.0.0.1:8000/redoc


---

## 📊 Example APIs

### Signup


POST /auth/signup


### Login


POST /auth/login


### Create Group


POST /groups


### Add Expense


POST /expenses


### Get Settlements


GET /groups/{group_id}/settlements


### Add Comment


POST /expenses/{expense_id}/comments

---

## 👨‍💻 Author

Aditi Veniwal

Backend Developer  
FastAPI | Python | PostgreSQL