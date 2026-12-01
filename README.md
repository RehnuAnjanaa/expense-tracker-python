# 💰 Personal Expense Tracker

A personal finance management application built using Python and Streamlit. Track expenses, manage transactions, and visualise spending patterns through an interactive dashboard.

## ✨ Features

- **User Authentication:** Create an account and log in using a username and password.
- **Secure Password Storage:** Passwords are hashed using PBKDF2-HMAC-SHA256 with individual random salts.
- **Interactive Dashboard:** View total spending, transaction count, and average expense.
- **Expense Management:** Add, edit, search, filter, and delete expenses.
- **Data Visualisation:** Explore category-wise and monthly spending through charts.
- **User-specific Records:** Each account accesses its own expense records.
- **Theme Selection:** Switch between Light Mode and Dark Mode.
- **SQLite Database:** Store user accounts and expense records locally.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| SQLite | Database management |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualisation |

## 📁 Project Structure

```text
expense-tracker-python/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── expenses.db  (created locally)
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd expense-tracker-python
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🗄️ Database

The application uses SQLite to store:

- User account information.
- Hashed passwords and password salts.
- Expense records associated with individual users.

The database is created automatically when the application starts.

## 🔐 Security Notes

- Passwords are not stored as plain text.
- SQL queries use parameterised statements.
- Expense operations are scoped to the authenticated user's ID.
- Local database files and virtual environments are excluded from Git.

**Note:** This is an educational portfolio project. The authentication implementation is intended for learning and demonstration, not as a production-ready identity or security system.

## 🚀 Future Improvements

- Export expenses to CSV and PDF.
- Add budget planning and spending limits.
- Add date-range filters.
- Introduce recurring expenses.
- Improve dashboard analytics.
- Deploy the application online.

## 👩‍💻 About the Project

This project was developed as a hands-on learning experience to explore Python programming, database operations, authentication, data analysis, and interactive application development.

**Built with Python and Streamlit.**
