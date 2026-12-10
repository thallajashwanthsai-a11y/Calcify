# 💚 Calcify – Smart Scientific Calculator

A modern, feature-rich desktop calculator application developed using **Python and CustomTkinter**. Calcify combines standard arithmetic operations, scientific calculations, a modern graphical interface, and SQLite-based calculation history to provide a smooth calculation experience.

---

## 📌 Project Overview

Calcify is a Python desktop application designed to perform everyday mathematical calculations as well as advanced scientific operations.

It features a modern dark green interface, interactive calculator buttons, keyboard support, and a persistent history system. The application demonstrates practical concepts of Python programming, GUI development, database integration, and safe mathematical expression evaluation.

## ✨ Features

### 1. Standard Calculator
- Addition (+)
- Subtraction (−)
- Multiplication (×)
- Division (÷)
- Modulo (%)
- Parentheses
- Square and power operations
- Square root

### 2. Scientific Calculator
- Sine (sin)
- Cosine (cos)
- Tangent (tan)
- Logarithm (log)
- Natural logarithm (ln)
- Square root (√)
- Cube root (∛)
- Factorial (!)
- Reciprocal (1/x)
- Mathematical constants (π and e)
- Square and cube operations

### 3. Calculation History
- Stores previous calculations.
- Uses SQLite database integration.
- Maintains history between application sessions.
- Displays calculations in a separate history panel.
- Provides an option to clear history.

### 4. User Interface
- Modern dark green theme.
- Interactive and rounded calculator buttons.
- Standard and scientific modes.
- Organized calculator and history panels.
- Responsive window layout.

### 5. Additional Capabilities
- Keyboard input support.
- Safe mathematical expression evaluation using Python AST.
- Input validation and error handling.
- Improved numerical result formatting.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CustomTkinter | Modern graphical interface |
| Tkinter | GUI events and variables |
| SQLite3 | Database and calculation history |
| AST | Safe expression evaluation |
| Math | Scientific calculations |
| Operator | Mathematical operations |

## 📂 Project Structure

```text
Calcify/
│
├── calcify_gui.py
│
├── calculator.py
│
├── calcify_history.db
│
└── README.md
```

**File descriptions:**

- `calcify_gui.py` – Main graphical application.
- `calculator.py` – Separate calculator logic module, if used.
- `calcify_history.db` – SQLite database storing calculation history.
- `README.md` – Project documentation.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or higher.
- pip package manager.
- Windows, Linux, or macOS.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Calcify
```

### Step 3: Install Dependencies

```bash
pip install customtkinter
```

### Step 4: Run the Application

```bash
python calcify_gui.py
```

The Calcify desktop application will launch.

## 🧮 How to Use

1. Launch the application.
2. Enter numbers using the calculator buttons or keyboard.
3. Select the required mathematical operation.
4. Press `=` to calculate the result.
5. Switch to Scientific Mode for advanced calculations.
6. View previous calculations in the History panel.
7. Use Clear History to remove saved calculation records.

## 🗄️ Database Integration

Calcify uses SQLite to store calculation history.

The database maintains:
- Calculation ID.
- Mathematical expression.
- Calculated result.
- Date and time of calculation.

SQLite provides lightweight local storage without requiring a separate database server.

## 🔐 Safe Expression Evaluation

Calcify uses Python's Abstract Syntax Tree (AST) module to evaluate mathematical expressions.

Instead of directly executing user input with Python's `eval()` function, the application processes permitted mathematical operations through a controlled evaluation system.

This helps restrict unsupported expressions and improve application safety.

## 🚀 Future Enhancements

Planned improvements include:

- Memory operations (MC, MR, M+, M−).
- Interactive calculation history.
- Light and dark theme switching.
- Advanced percentage calculations.
- Export history to CSV and PDF.
- Unit conversion functionality.
- Customizable calculator themes.
- Additional scientific operations.

## 🎯 Learning Outcomes

This project demonstrates practical knowledge of:

- Python object-oriented programming.
- GUI application development.
- Event-driven programming.
- Database connectivity using SQLite.
- Mathematical expression processing.
- Exception handling and input validation.
- Software design and user interface principles.

## 👨‍💻 Project Information

**Project Name:** Calcify

**Project Type:** Desktop Application

**Programming Language:** Python

**Framework:** CustomTkinter

**Database:** SQLite

**Developer:** Project Creator

---

## 📜 License

This project is intended for educational and personal development purposes. You may add an appropriate open-source license when publishing the repository.

---

⭐ If you find Calcify interesting, consider giving the repository a star!
