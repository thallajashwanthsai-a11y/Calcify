# 💚 Calcify – Smart Scientific Calculator

A modern, feature-rich desktop scientific calculator built using **Python and CustomTkinter**.

Calcify combines standard arithmetic operations, advanced scientific calculations, a modern graphical interface, and SQLite-powered calculation history in one application.

## 📸 Application Preview

### 🌙 Dark Mode
![Calcify Dark Mode](screenshots/dark-mode.png)

### ☀️ Light Mode
![Calcify Light Mode](screenshots/light-mode.png)

### 🔬 Scientific Mode
![Calcify Scientific Mode](screenshots/scientific-mode.png)

---

## 📌 Project Overview

Calcify is a desktop calculator designed to make everyday and scientific calculations simple, convenient, and efficient.

It features a modern green-themed interface, light and dark appearance modes, interactive calculator buttons, keyboard input support, and persistent calculation history.

This project demonstrates practical implementation of Python programming, object-oriented development, GUI design, database integration, and safe mathematical expression evaluation.

## ✨ Key Features

### 1. Standard Calculator
- Addition, subtraction, multiplication, and division.
- Modulo operations.
- Parentheses and mathematical expressions.
- Square and power operations.
- Square root calculations.

### 2. Scientific Calculator
- Sine (sin), cosine (cos), and tangent (tan).
- Logarithm (log) and natural logarithm (ln).
- Square root and cube root.
- Factorial calculations.
- Reciprocal (1/x).
- Mathematical constants: π and e.
- Square and cube operations.

### 3. Calculation History
- Automatically stores previous calculations.
- SQLite database integration.
- Persistent history between application sessions.
- Separate calculation history panel.
- Clear history functionality.

### 4. Modern User Interface
- Modern green-themed design.
- Light and dark appearance modes.
- Interactive rounded calculator buttons.
- Standard and scientific calculator functionality.
- Organized calculator and history panels.

### 5. Additional Capabilities
- Keyboard input support.
- Controlled mathematical expression evaluation using Python AST.
- Input validation and error handling.
- Improved numerical result formatting.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CustomTkinter | Modern graphical interface |
| Tkinter | GUI functionality |
| SQLite3 | Calculation history storage |
| AST | Controlled expression evaluation |
| Math | Scientific calculations |
| Operator | Mathematical operations |
| PyInstaller | Windows executable packaging |

## 📂 Project Structure

```text
caluculator project/
│
├── calcify_gui.py
├── calcify_backup.py
├── calculator.py
├── Calcify.spec
├── requirements.txt
├── calcify_history.db
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── dark-mode.png
│   ├── light-mode.png
│   └── scientific-mode.png
│
├── build/
│
└── dist/
    └── Calcify.exe
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or higher.
- pip package manager.
- Windows operating system.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd "caluculator project"
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Calcify

```bash
python calcify_gui.py
```

The Calcify desktop application will launch.

## 🖥️ Windows Executable

Calcify is also packaged as a standalone Windows application using PyInstaller.

**Executable location:**

```text
dist/Calcify.exe
```

Download the executable from the repository or its GitHub Releases page when available.

A separate Python installation is not required to run a properly packaged standalone executable.

## 🗄️ Database Integration

Calcify uses SQLite for storing calculation history.

The database stores:
- Calculation ID.
- Mathematical expression.
- Calculated result.
- Date and time of calculation.

SQLite provides lightweight local database storage without requiring a separate database server.

## 🔐 Safe Expression Evaluation

Calcify uses Python's Abstract Syntax Tree (AST) module to process mathematical expressions.

Instead of directly executing user input through Python's `eval()` function, the application uses a controlled evaluation approach to permit supported mathematical operations.

This helps prevent unsupported expressions from being executed.

## 🚀 Future Enhancements

- Memory operations (MC, MR, M+, M−).
- Export calculation history to CSV and PDF.
- Unit conversion functionality.
- Customizable calculator themes.
- Additional scientific operations.
- Improved user experience and accessibility.

## 🎯 Learning Outcomes

This project demonstrates practical knowledge of:

- Python object-oriented programming.
- GUI application development.
- Event-driven programming.
- SQLite database integration.
- Mathematical expression processing.
- Exception handling and input validation.
- Software packaging using PyInstaller.
- Git and GitHub version control.

## 👨‍💻 Project Information

| Category | Details |
|---|---|
| Project Name | Calcify |
| Project Type | Desktop Application |
| Programming Language | Python |
| GUI Framework | CustomTkinter |
| Database | SQLite |
| Packaging Tool | PyInstaller |

## 📜 License

This project is developed for educational and personal development purposes.

An open-source license can be added when the project is officially published.

---

⭐ If you find Calcify interesting, consider giving the repository a star!

**Built with 💚 using Python.**