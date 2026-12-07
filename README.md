# 📚 Library Management System

A simple yet structured **Command-Line Library Management System** built with Python. This project demonstrates Object-Oriented Programming (OOP), modular architecture, input validation, and basic library operations.

Manage books, users, and borrowing activities through an interactive terminal-based interface.

## ✨ Features

### 📖 Book Management
- Add and remove books.
- Display all available books.
- Search books by title.
- View detailed book information.
- Calculate discounted prices.
- Compare two books.
- Convert book prices to integers.
- Calculate title length.
- Calculate the total price of all books.

### 👤 User Management
- Register new library users.
- Display registered users.
- Borrow books.
- Return borrowed books.
- View borrowed books for each user.
- Track the number of borrowed books.

### ⚙️ Technical Highlights
- Object-Oriented Programming (OOP).
- Modular project structure.
- Separation of responsibilities.
- Static methods for input validation.
- Custom object behavior using Python special methods:
  - `__init__`
  - `__str__`
  - `__int__`
  - `__len__`
  - `__eq__`
  - `__call__`
- Callable search engine.
- Input validation and error handling.
- No external dependencies.

## 🛠️ Technologies

- **Language:** Python 3
- **Interface:** Command-Line Interface (CLI)
- **Dependencies:** Python Standard Library only

## 📂 Project Structure

```text
LibraryManagement/
│
├── main.py
│
├── models/
│   ├── book.py
│   └── user.py
│
├── services/
│   ├── library.py
│   ├── search_engine.py
│   └── helpers.py
│
├── validation/
│   └── validators.py
│
└── menu/
    ├── console_menu.py
    ├── book_menu.py
    ├── user_menu.py
    └── input_helper.py
```

## 🚀 Getting Started

### Prerequisites

Make sure Python 3 is installed on your system.

Check your Python version:

```bash
python --version
```

### Installation

Clone the repository:

```bash
git clone https://github.com/Farhad0626/Library-Management-System
```

Navigate to the project directory:

```bash
cd LibraryManagement
```

### Run the Application

Start the application using:

```bash
python main.py
```

The interactive menus will guide you through the available library operations.

## 🧠 Project Purpose

This project was developed as a practical exercise in Python programming and software design.

Its main goal is to apply OOP concepts, practice modular code organization, and build a maintainable command-line application.

## 📌 Future Improvements

- Persistent data storage using a database.
- Book availability and borrowing history.
- User authentication and roles.
- Automated unit testing.
- Improved search and filtering capabilities.

---

**Built with Python 🐍**
