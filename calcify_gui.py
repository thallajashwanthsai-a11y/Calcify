
import customtkinter as ctk
import tkinter as tk
import ast
import operator
import math
import sqlite3
import os


# ==========================================
# CALCIFY - GREEN PRO SCIENTIFIC EDITION
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class Calcify:

    def __init__(self, root):

        self.root = root
        self.root.title("Calcify | Green Pro")
        self.root.geometry("850x760")
        self.root.minsize(700, 650)
        self.root.configure(fg_color="#0B1F16")

        self.expression = ""
        self.last_was_result = False
        self.history = []
        self.scientific_mode = False

        # Color palette
        self.bg_color = "#0B1F16"
        self.card_color = "#142C20"
        self.display_color = "#193A2A"
        self.number_color = "#234633"
        self.number_hover = "#326548"
        self.operator_color = "#28563C"
        self.operator_hover = "#36744F"
        self.accent_color = "#39E58C"
        self.accent_hover = "#25C978"
        self.danger_color = "#963E43"
        self.danger_hover = "#B64C52"
        self.text_color = "#F4FFF8"
        self.secondary_text = "#A2C4AE"

        self.expression_var = tk.StringVar()
        self.result_var = tk.StringVar(value="0")

        self.setup_database()
        self.create_ui()
        self.load_history()
        self.bind_keyboard()

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_application
        )

    # ======================================
    # DATABASE SETUP
    # ======================================

    def setup_database(self):

        database_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "calcify_history.db"
        )

        self.connection = sqlite3.connect(database_path)
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS calculation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                expression TEXT NOT NULL,
                result TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        self.connection.commit()

    # ======================================
    # LOAD HISTORY
    # ======================================

    def load_history(self):

        self.cursor.execute("""
            SELECT expression, result
            FROM calculation_history
            ORDER BY id DESC
            LIMIT 100
        """)

        saved_entries = self.cursor.fetchall()

        for expression, result in reversed(saved_entries):

            self.add_history(
                expression,
                result,
                save_to_database=False
            )

    # ======================================
    # CLOSE APPLICATION
    # ======================================

    def close_application(self):

        self.connection.close()
        self.root.destroy()

    # ======================================
    # MAIN USER INTERFACE
    # ======================================

    def create_ui(self):

        main_frame = ctk.CTkFrame(
            self.root,
            fg_color=self.bg_color,
            corner_radius=0
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=18
        )

        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=0)
        main_frame.grid_rowconfigure(0, weight=1)

        # Calculator panel
        self.calculator_panel = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        self.calculator_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 12)
        )

        # History panel
        self.history_panel = ctk.CTkFrame(
            main_frame,
            fg_color=self.card_color,
            corner_radius=20,
            width=260
        )

        self.history_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(12, 0)
        )

        self.history_panel.grid_propagate(False)

        self.create_calculator()
        self.create_history_panel()

    # ======================================
    # CALCULATOR UI
    # ======================================

    def create_calculator(self):

        panel = self.calculator_panel

        # Header
        header = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        header.pack(fill="x", pady=(5, 20))

        ctk.CTkLabel(
            header,
            text="CALCIFY",
            font=("Segoe UI", 27, "bold"),
            text_color=self.accent_color
        ).pack(side="left")

        # Mode switch button
        self.mode_button = ctk.CTkButton(
            header,
            text="SCIENTIFIC MODE",
            font=("Segoe UI", 11, "bold"),
            fg_color=self.operator_color,
            hover_color=self.operator_hover,
            text_color=self.text_color,
            corner_radius=10,
            width=145,
            height=35,
            command=self.toggle_scientific_mode
        )

        self.mode_button.pack(side="right", padx=5)

        # Display
        display_frame = ctk.CTkFrame(
            panel,
            fg_color=self.display_color,
            corner_radius=22,
            height=145
        )

        display_frame.pack(fill="x", pady=(0, 15))
        display_frame.pack_propagate(False)

        # DEG indicator
        ctk.CTkLabel(
            display_frame,
            text="DEG",
            font=("Segoe UI", 10, "bold"),
            text_color=self.accent_color
        ).place(
            x=18,
            y=12
        )

        ctk.CTkLabel(
            display_frame,
            textvariable=self.expression_var,
            font=("Segoe UI", 16),
            text_color=self.secondary_text,
            anchor="e"
        ).pack(
            fill="x",
            padx=18,
            pady=(20, 5)
        )

        ctk.CTkLabel(
            display_frame,
            textvariable=self.result_var,
            font=("Segoe UI", 34, "bold"),
            text_color=self.text_color,
            anchor="e"
        ).pack(
            fill="x",
            padx=18,
            pady=5
        )

        # Scientific buttons
        self.scientific_frame = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        scientific_buttons = [
            ["sin", "cos", "tan", "π"],
            ["log", "ln", "e", "x³"],
            ["∛x", "x!", "1/x", "√"]
        ]

        for col in range(4):

            self.scientific_frame.grid_columnconfigure(
                col,
                weight=1,
                uniform="scientific"
            )

        for row_index, row in enumerate(scientific_buttons):

            self.scientific_frame.grid_rowconfigure(
                row_index,
                weight=1
            )

            for col_index, text in enumerate(row):

                normal, hover, text_color = (
                    self.get_button_colors(text)
                )

                button = ctk.CTkButton(
                    self.scientific_frame,
                    text=text,
                    font=("Segoe UI", 14, "bold"),
                    fg_color=normal,
                    hover_color=hover,
                    text_color=text_color,
                    corner_radius=12,
                    height=38,
                    command=lambda value=text: (
                        self.button_click(value)
                    )
                )

                button.grid(
                    row=row_index,
                    column=col_index,
                    padx=3,
                    pady=3,
                    sticky="nsew"
                )

        # Standard calculator buttons
        self.button_frame = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        self.button_frame.pack(
            fill="both",
            expand=True
        )

        buttons = [
            ["AC", "DEL", "(", ")"],
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "−"],
            ["0", ".", "%", "+"],
            ["√", "x²", "^", "="]
        ]

        for col in range(4):

            self.button_frame.grid_columnconfigure(
                col,
                weight=1,
                uniform="buttons"
            )

        for row in range(6):

            self.button_frame.grid_rowconfigure(
                row,
                weight=1,
                uniform="buttons"
            )

        for row_index, row in enumerate(buttons):

            for col_index, text in enumerate(row):

                normal, hover, text_color = (
                    self.get_button_colors(text)
                )

                button = ctk.CTkButton(
                    self.button_frame,
                    text=text,
                    font=("Segoe UI", 18, "bold"),
                    fg_color=normal,
                    hover_color=hover,
                    text_color=text_color,
                    corner_radius=15,
                    height=48,
                    command=lambda value=text: (
                        self.button_click(value)
                    )
                )

                button.grid(
                    row=row_index,
                    column=col_index,
                    padx=4,
                    pady=4,
                    sticky="nsew"
                )

        ctk.CTkLabel(
            panel,
            text="SIMPLE  •  SMART  •  POWERFUL",
            font=("Segoe UI", 9, "bold"),
            text_color=self.secondary_text
        ).pack(pady=(8, 2))

    # ======================================
    # SCIENTIFIC MODE SWITCH
    # ======================================

    def toggle_scientific_mode(self):

        self.scientific_mode = not self.scientific_mode

        if self.scientific_mode:

            self.scientific_frame.pack(
                fill="x",
                pady=(0, 5),
                before=self.button_frame
            )

            self.mode_button.configure(
                text="STANDARD MODE",
                fg_color=self.accent_color,
                hover_color=self.accent_hover,
                text_color="#082116"
            )

        else:

            self.scientific_frame.pack_forget()

            self.mode_button.configure(
                text="SCIENTIFIC MODE",
                fg_color=self.operator_color,
                hover_color=self.operator_hover,
                text_color=self.text_color
            )

    # ======================================
    # HISTORY PANEL
    # ======================================

    def create_history_panel(self):

        panel = self.history_panel

        heading = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        heading.pack(
            fill="x",
            padx=15,
            pady=(22, 12)
        )

        ctk.CTkLabel(
            heading,
            text="HISTORY",
            font=("Segoe UI", 19, "bold"),
            text_color=self.accent_color
        ).pack(anchor="w")

        ctk.CTkLabel(
            panel,
            text="Your previous calculations",
            font=("Segoe UI", 11),
            text_color=self.secondary_text
        ).pack(
            anchor="w",
            padx=15,
            pady=(0, 15)
        )

        self.history_container = ctk.CTkScrollableFrame(
            panel,
            fg_color="transparent",
            scrollbar_button_color=self.operator_color,
            scrollbar_button_hover_color=self.accent_color
        )

        self.history_container.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=5
        )

        self.empty_history_label = ctk.CTkLabel(
            self.history_container,
            text="No calculations yet.\n\nYour history will appear here.",
            font=("Segoe UI", 12),
            text_color=self.secondary_text,
            justify="center"
        )

        self.empty_history_label.pack(
            padx=10,
            pady=30
        )

        ctk.CTkButton(
            panel,
            text="CLEAR HISTORY",
            font=("Segoe UI", 12, "bold"),
            fg_color=self.danger_color,
            hover_color=self.danger_hover,
            corner_radius=12,
            height=42,
            command=self.clear_history
        ).pack(
            fill="x",
            padx=15,
            pady=18
        )

    # ======================================
    # ADD CALCULATION TO HISTORY
    # ======================================

    def add_history(
        self,
        expression,
        result,
        save_to_database=True
    ):

        self.empty_history_label.pack_forget()

        display_expression = self.format_expression(
            str(expression)
        )

        self.history.append({
            "expression": display_expression,
            "result": str(result)
        })

        if save_to_database:

            self.cursor.execute("""
                INSERT INTO calculation_history
                (expression, result)
                VALUES (?, ?)
            """, (str(expression), str(result)))

            self.connection.commit()

        history_card = ctk.CTkFrame(
            self.history_container,
            fg_color=self.display_color,
            corner_radius=12
        )

        history_card.pack(
            fill="x",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            history_card,
            text=display_expression,
            font=("Segoe UI", 12),
            text_color=self.secondary_text,
            anchor="e",
            justify="right",
            wraplength=205
        ).pack(
            fill="x",
            padx=10,
            pady=(10, 3)
        )

        ctk.CTkLabel(
            history_card,
            text="= " + str(result),
            font=("Segoe UI", 17, "bold"),
            text_color=self.accent_color,
            anchor="e",
            justify="right",
            wraplength=205
        ).pack(
            fill="x",
            padx=10,
            pady=(3, 10)
        )

    # ======================================
    # CLEAR HISTORY
    # ======================================

    def clear_history(self):

        self.cursor.execute(
            "DELETE FROM calculation_history"
        )

        self.connection.commit()
        self.history = []

        for widget in self.history_container.winfo_children():
            widget.destroy()

        self.empty_history_label = ctk.CTkLabel(
            self.history_container,
            text="No calculations yet.\n\nYour history will appear here.",
            font=("Segoe UI", 12),
            text_color=self.secondary_text,
            justify="center"
        )

        self.empty_history_label.pack(
            padx=10,
            pady=30
        )

    # ======================================
    # BUTTON COLORS
    # ======================================

    def get_button_colors(self, text):

        if text == "=":

            return (
                self.accent_color,
                self.accent_hover,
                "#082116"
            )

        if text == "AC":

            return (
                self.danger_color,
                self.danger_hover,
                self.text_color
            )

        if text in [
            "DEL", "(", ")", "+", "−", "×",
            "÷", "%", "^", "√", "x²",
            "sin", "cos", "tan", "log", "ln",
            "π", "e", "x³", "∛x", "x!", "1/x"
        ]:

            return (
                self.operator_color,
                self.operator_hover,
                self.text_color
            )

        return (
            self.number_color,
            self.number_hover,
            self.text_color
        )

    # ======================================
    # BUTTON ACTIONS
    # ======================================

    def button_click(self, value):

        if value == "AC":
            self.clear()
            return

        if value == "DEL":
            self.delete()
            return

        if value == "=":
            self.calculate()
            return

        if value == "√":
            self.apply_scientific_function("sqrt")
            return

        if value in [
            "sin", "cos", "tan", "log",
            "ln", "∛x", "x!"
        ]:

            function_names = {
                "∛x": "cbrt",
                "x!": "factorial"
            }

            function = function_names.get(value, value)

            self.apply_scientific_function(function)
            return

        if value == "x²":
            self.apply_power(2)
            return

        if value == "x³":
            self.apply_power(3)
            return

        if value == "1/x":
            self.apply_reciprocal()
            return

        if value == "π":
            self.insert_constant("pi")
            return

        if value == "e":
            self.insert_constant("e")
            return

        if self.last_was_result:

            if (
                value.isdigit()
                or value == "."
                or value == "("
                or value in ["π", "e"]
            ):

                self.expression = ""
                self.result_var.set("0")

            self.last_was_result = False

        symbols = {
            "×": "*",
            "÷": "/",
            "−": "-",
            "^": "**"
        }

        self.expression += symbols.get(value, value)

        self.update_display()

    # ======================================
    # SCIENTIFIC FUNCTIONS
    # ======================================

    def apply_scientific_function(self, function):

        if not self.expression:
            return

        self.expression = (
            f"{function}({self.expression})"
        )

        self.last_was_result = False
        self.update_display()

    def apply_power(self, power):

        if not self.expression:
            return

        self.expression = (
            f"({self.expression})**{power}"
        )

        self.last_was_result = False
        self.update_display()

    def apply_reciprocal(self):

        if not self.expression:
            return

        self.expression = (
            f"(1/({self.expression}))"
        )

        self.last_was_result = False
        self.update_display()

    def insert_constant(self, constant):

        if self.last_was_result:

            self.expression = ""
            self.result_var.set("0")

        self.last_was_result = False

        self.expression += constant
        self.update_display()

    # ======================================
    # CLEAR DISPLAY
    # ======================================

    def clear(self):

        self.expression = ""
        self.expression_var.set("")
        self.result_var.set("0")
        self.last_was_result = False

    # ======================================
    # DELETE LAST CHARACTER
    # ======================================

    def delete(self):

        if self.last_was_result:
            self.clear()
            return

        self.expression = self.expression[:-1]

        self.update_display()

        if not self.expression:
            self.result_var.set("0")

    # ======================================
    # FORMAT EXPRESSION
    # ======================================

    def format_expression(self, expression):

        return (
            expression
            .replace("**", "^")
            .replace("*", "×")
            .replace("/", "÷")
            .replace("-", "−")
        )

    # ======================================
    # UPDATE DISPLAY
    # ======================================

    def update_display(self):

        self.expression_var.set(
            self.format_expression(self.expression)
        )

    # ======================================
    # FORMAT RESULT
    # ======================================

    def format_result(self, result):

        if isinstance(result, float):

            if not math.isfinite(result):
                return "Invalid result"

            # Avoid tiny floating-point errors
            if abs(result) < 1e-12:
                return "0"

            if abs(result) >= 1e12 or abs(result) < 1e-10:
                return f"{result:.8e}"

            formatted = f"{result:.10f}"

            return formatted.rstrip("0").rstrip(".")

        return str(result)

    # ======================================
    # SAFE EXPRESSION EVALUATOR
    # ======================================

    def safe_calculate(self, expression):

        allowed_operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Mod: operator.mod,
            ast.Pow: operator.pow
        }

        scientific_functions = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "log": math.log10,
            "ln": math.log,
            "cbrt": lambda x: math.copysign(
                abs(x) ** (1 / 3), x
            ),
            "factorial": math.factorial
        }

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            elif isinstance(node, ast.Constant):

                if type(node.value) not in (int, float):
                    raise ValueError("Invalid number")

                return node.value

            elif isinstance(node, ast.Name):

                constants = {
                    "pi": math.pi,
                    "e": math.e
                }

                if node.id not in constants:
                    raise ValueError("Invalid constant")

                return constants[node.id]

            elif isinstance(node, ast.BinOp):

                operator_type = type(node.op)

                if operator_type not in allowed_operators:
                    raise ValueError("Invalid operator")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if operator_type == ast.Pow:

                    if abs(right) > 1000:
                        raise ValueError("Exponent too large")

                    if abs(left) > 1e100:
                        raise ValueError("Number too large")

                result = allowed_operators[operator_type](
                    left,
                    right
                )

                return self.check_result(result)

            elif isinstance(node, ast.UnaryOp):

                value = evaluate(node.operand)

                if isinstance(node.op, ast.UAdd):
                    return value

                if isinstance(node.op, ast.USub):
                    return -value

                raise ValueError("Invalid operation")

            elif isinstance(node, ast.Call):

                if (
                    isinstance(node.func, ast.Name)
                    and node.func.id in scientific_functions
                    and len(node.args) == 1
                    and not node.keywords
                ):

                    function_name = node.func.id
                    value = evaluate(node.args[0])

                    if function_name == "sqrt" and value < 0:
                        raise ValueError("Negative square root")

                    if function_name in ["log", "ln"] and value <= 0:
                        raise ValueError("Logarithm domain error")

                    if function_name == "factorial":

                        if (
                            not isinstance(value, (int, float))
                            or not math.isfinite(value)
                            or not float(value).is_integer()
                            or value < 0
                        ):
                            raise ValueError(
                                "Factorial needs a non-negative integer"
                            )

                        if value > 170:
                            raise ValueError("Factorial too large")

                    result = scientific_functions[function_name](
                        value
                    )

                    return self.check_result(result)

                raise ValueError("Invalid function")

            else:
                raise ValueError("Invalid expression")

        tree = ast.parse(expression, mode="eval")

        return evaluate(tree)

    # ======================================
    # CHECK RESULT
    # ======================================

    def check_result(self, result):

        if isinstance(result, complex):
            raise ValueError("Complex numbers not supported")

        if isinstance(result, int) and result.bit_length() > 1024:
            raise ValueError("Number too large")

        if isinstance(result, float) and not math.isfinite(result):
            raise ValueError("Invalid result")

        return result

    # ======================================
    # CALCULATION
    # ======================================

    def calculate(self):

        if not self.expression:
            return

        try:

            original_expression = self.expression

            result = self.safe_calculate(
                original_expression
            )

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            formatted_result = self.format_result(result)

            self.result_var.set(formatted_result)

            self.add_history(
                original_expression,
                formatted_result
            )

            self.last_was_result = True

        except ZeroDivisionError:

            self.result_var.set("Cannot divide by zero")
            self.last_was_result = True

        except (
            ValueError,
            SyntaxError,
            TypeError,
            OverflowError
        ):

            self.result_var.set("Invalid expression")
            self.last_was_result = True

        except sqlite3.Error:

            self.result_var.set("History database error")
            self.last_was_result = True

        except Exception:

            self.result_var.set("Calculation error")
            self.last_was_result = True

    # ======================================
    # KEYBOARD SUPPORT
    # ======================================

    def bind_keyboard(self):

        self.root.bind(
            "<Return>",
            lambda event: self.calculate()
        )

        self.root.bind(
            "<KP_Enter>",
            lambda event: self.calculate()
        )

        self.root.bind(
            "<BackSpace>",
            lambda event: self.delete()
        )

        self.root.bind(
            "<Escape>",
            lambda event: self.clear()
        )

        self.root.bind(
            "<Key>",
            self.handle_keyboard
        )

    def handle_keyboard(self, event):

        key = event.char

        allowed_keys = "0123456789.+-%()*/^"

        if key in allowed_keys:
            self.button_click(key)

        elif key == "=":
            self.calculate()


# ==========================================
# START CALCIFY
# ==========================================

if __name__ == "__main__":

    root = ctk.CTk()

    app = Calcify(root)

    root.mainloop()
