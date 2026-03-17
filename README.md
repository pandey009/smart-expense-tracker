# Smart Expense Tracker 💰📊

A professional Full-Stack application for tracking daily expenses. Built with a Python-powered REST API backend and a clean Tkinter GUI frontend.

## 🚀 Features
- **Add Expenses**: Track amount, category, date, and notes.
- **REST API**: Decoupled backend architecture using Flask and SQLite.
- **Visual Analytics**: Interactive pie charts using Matplotlib to see spending habits.
- **Data Persistence**: Uses SQLAlchemy to store data securely in a local database.
- **Dynamic Updates**: Real-time total calculation and table refreshes.

## 🛠 Tech Stack
- **Frontend**: Python (Tkinter + CustomTkinter)
- **Backend**: Python (Flask + SQLAlchemy)
- **Database**: SQLite3
- **Visualization**: Matplotlib
- **Network**: Requests library

## ⚙️ Installation & Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Backend (The Brain)**:
   ```bash
   python backend/app.py
   ```

3. **Run the Frontend (The Face)**:
   ```bash
   python frontend/main.py
   ```

## 🏗 Project Structure
```text
smart_expense_tracker/
├── backend/
│   ├── app.py          (Flask Routes)
│   ├── models.py       (Database Schema)
│   └── expenses.db     (SQLite Database - Auto-created)
├── frontend/
│   └── main.py         (Tkinter GUI)
├── .gitignore
└── requirements.txt
```

## 📝 Learning Concepts
This project demonstrates:
- **CRUD Operations**: Create, Read, and Delete.
- **Client-Server Architecture**: How a GUI talks to an API.
- **JSON Data Exchange**: Handling API responses.
- **Database Management**: Using Object Relational Mapping (ORM).
