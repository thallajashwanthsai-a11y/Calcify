
import customtkinter as ctk
import tkinter as tk
import ast
import operator
import math
import sqlite3
import os


# ==========================================================
# CALCIFY - GREEN PRO SCIENTIFIC CALCULATOR
# ==========================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class Calcify:

    def __init__(self, root):

        self.root = root
        self.root.title("Calcify - Scientific Calculator")
        self.root.geometry("1100x760")
        self.root.minsize(760, 650)

        self.expression = ""
        self.result = ""

        self.scientific_mode = False
        self.light_mode = False

        self.history = []
        self.current_layout = None

        self.db_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "calcify_history.db"
        )

        self.setup_database()
        self.load_history()
        self.set_colors()

        self.root.bind("<Key>", self.handle_keyboard)
        self.root.bind("<Configure>", self.handle_resize)

        self.build_ui()

    # ======================================================
    # DATABASE
    # ======================================================

    def setup_database(self):

        connection = sqlite3.connect(self.db_path)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS calculation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                expression TEXT NOT NULL,
                result TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()
        connection.close()

    def load_history(self):

        connection = sqlite3.connect(self.db_path)

        rows = connection.execute("""
            SELECT expression, result
            FROM calculation_history
            ORDER BY id DESC
            LIMIT 100
        """).fetchall()

        connection.close()

        self.history = [
            {"expression": row[0], "result": row[1]}
            for row in rows
        ]

    def save_history(self, expression, result):

        connection = sqlite3.connect(self.db_path)

        connection.execute("""
            INSERT INTO calculation_history
            (expression, result)
            VALUES (?, ?)
        """, (expression, str(result)))

        connection.commit()
        connection.close()

    def clear_history(self):

        connection = sqlite3.connect(self.db_path)

        connection.execute(
            "DELETE FROM calculation_history"
        )

        connection.commit()
        connection.close()

        self.history.clear()
        self.refresh_history()

    # ======================================================
    # THEME COLORS
    # ======================================================

    def set_colors(self):

        if self.light_mode:

            self.bg_color = "#F2F5F3"
            self.card_color = "#FFFFFF"
            self.display_color = "#E7F0EA"

            self.text_color = "#17251D"
            self.secondary_text = "#65766B"

            self.accent_color = "#16A765"
            self.accent_hover = "#12834F"

            self.operator_color = "#DCE9E0"
            self.operator_hover = "#C9DCCF"

            self.danger_color = "#FCE3E3"
            self.danger_hover = "#F5CACA"

            self.border_color = "#D5E1D8"

        else:

            self.bg_color = "#101713"
            self.card_color = "#19231D"
            self.display_color = "#202D25"

            self.text_color = "#F1F7F2"
            self.secondary_text = "#A0B2A5"

            self.accent_color = "#20C878"
            self.accent_hover = "#18A862"

            self.operator_color = "#29382E"
            self.operator_hover = "#364A3C"

            self.danger_color = "#542B2B"
            self.danger_hover = "#713737"

            self.border_color = "#304137"

    # ======================================================
    # MAIN USER INTERFACE
    # ======================================================

    def build_ui(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        self.current_layout = None

        self.root.configure(
            fg_color=self.bg_color
        )

        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        # HEADER

        header = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )

        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=25,
            pady=(20, 15)
        )

        header.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            header,
            text="CALCIFY",
            font=("Segoe UI", 30, "bold"),
            text_color=self.accent_color
        )

        title.grid(
            row=0,
            column=0,
            sticky="w"
        )

        subtitle = ctk.CTkLabel(
            header,
            text="Smart Scientific Calculator",
            font=("Segoe UI", 12),
            text_color=self.secondary_text
        )

        subtitle.grid(
            row=1,
            column=0,
            sticky="w"
        )

        # HEADER BUTTON CONTAINER

        header_buttons = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        header_buttons.grid(
            row=0,
            column=1,
            rowspan=2,
            sticky="e"
        )

        # LIGHT / DARK BUTTON

        self.theme_button = ctk.CTkButton(
            header_buttons,
            text="DARK MODE" if self.light_mode else "LIGHT MODE",
            width=120,
            height=36,
            fg_color=self.operator_color,
            hover_color=self.operator_hover,
            text_color=self.text_color,
            command=self.toggle_theme
        )

        self.theme_button.pack(
            side="left",
            padx=5
        )

        # SCIENTIFIC MODE BUTTON
        # Positioned beside the theme button.

        self.mode_button = ctk.CTkButton(
            header_buttons,
            text=(
                "SCIENTIFIC ON"
                if self.scientific_mode
                else "SCIENTIFIC OFF"
            ),
            width=145,
            height=36,
            fg_color=(
                self.accent_color
                if self.scientific_mode
                else self.operator_color
            ),
            hover_color=(
                self.accent_hover
                if self.scientific_mode
                else self.operator_hover
            ),
            text_color=(
                "#082116"
                if self.scientific_mode
                else self.text_color
            ),
            command=self.toggle_scientific
        )

        self.mode_button.pack(
            side="left",
            padx=5
        )

        # CONTENT FRAME

        self.content_frame = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )

        self.content_frame.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=20,
            pady=(0, 20)
        )

        self.calculator_panel = ctk.CTkFrame(
            self.content_frame,
            fg_color=self.card_color,
            corner_radius=18,
            border_width=1,
            border_color=self.border_color
        )

        self.history_panel = ctk.CTkFrame(
            self.content_frame,
            fg_color=self.card_color,
            corner_radius=18,
            border_width=1,
            border_color=self.border_color
        )

        self.build_calculator()
        self.build_history_panel()

        self.root.after(
            150,
            self.update_responsive_layout
        )

    # ======================================================
    # RESPONSIVE LAYOUT
    # ======================================================

    def handle_resize(self, event):

        if event.widget == self.root:
            self.update_responsive_layout()

    def update_responsive_layout(self):

        if not self.root.winfo_exists():
            return

        width = self.root.winfo_width()

        if width <= 1:
            return

        new_layout = (
            "desktop" if width >= 950 else "stacked"
        )

        if new_layout == self.current_layout:
            return

        self.current_layout = new_layout

        self.calculator_panel.grid_forget()
        self.history_panel.grid_forget()

        if new_layout == "desktop":

            # DESKTOP: SIDE BY SIDE

            self.content_frame.grid_columnconfigure(
                0, weight=3
            )

            self.content_frame.grid_columnconfigure(
                1, weight=2
            )

            self.content_frame.grid_rowconfigure(
                0, weight=1
            )

            self.content_frame.grid_rowconfigure(
                1, weight=0
            )

            self.calculator_panel.grid(
                row=0,
                column=0,
                sticky="nsew",
                padx=(5, 10),
                pady=5
            )

            self.history_panel.grid(
                row=0,
                column=1,
                sticky="nsew",
                padx=(10, 5),
                pady=5
            )

        else:

            # SMALLER WINDOW: STACKED

            self.content_frame.grid_columnconfigure(
                0, weight=1
            )

            self.content_frame.grid_columnconfigure(
                1, weight=0
            )

            self.content_frame.grid_rowconfigure(
                0, weight=3
            )

            self.content_frame.grid_rowconfigure(
                1, weight=2
            )

            self.calculator_panel.grid(
                row=0,
                column=0,
                sticky="nsew",
                padx=5,
                pady=5
            )

            self.history_panel.grid(
                row=1,
                column=0,
                sticky="nsew",
                padx=5,
                pady=5
            )

    # ======================================================
    # CALCULATOR INTERFACE
    # ======================================================

    def build_calculator(self):

        self.calculator_panel.grid_columnconfigure(
            0, weight=1
        )

        self.calculator_panel.grid_rowconfigure(
            1, weight=1
        )

        # DISPLAY

        display_frame = ctk.CTkFrame(
            self.calculator_panel,
            fg_color=self.display_color,
            corner_radius=14
        )

        display_frame.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=18,
            pady=(20, 15)
        )

        self.expression_label = ctk.CTkLabel(
            display_frame,
            text=self.expression or "0",
            font=("Segoe UI", 25),
            text_color=self.secondary_text,
            anchor="e"
        )

        self.expression_label.pack(
            fill="x",
            padx=15,
            pady=(15, 5)
        )

        self.result_label = ctk.CTkLabel(
            display_frame,
            text=self.result,
            font=("Segoe UI", 34, "bold"),
            text_color=self.text_color,
            anchor="e"
        )

        self.result_label.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        # KEYPAD

        self.button_frame = ctk.CTkFrame(
            self.calculator_panel,
            fg_color="transparent"
        )

        self.button_frame.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=18,
            pady=(0, 18)
        )

        for col in range(5):

            self.button_frame.grid_columnconfigure(
                col,
                weight=1,
                uniform="buttons"
            )

        for row in range(7):

            self.button_frame.grid_rowconfigure(
                row,
                weight=1,
                uniform="button_rows"
            )

        if self.scientific_mode:

            buttons = [
                ["sin", "cos", "tan", "log", "ln"],
                ["π", "e", "√", "∛x", "x²"],
                ["x³", "x!", "1/x", "^", "("],
                [")", "AC", "DEL", "%", "÷"],
                ["7", "8", "9", "×", "−"],
                ["4", "5", "6", "+", "="],
                ["1", "2", "3", "0", "."]
            ]

        else:

            buttons = [
                ["AC", "DEL", "(", ")", "÷"],
                ["7", "8", "9", "×", "−"],
                ["4", "5", "6", "+", "%"],
                ["1", "2", "3", "0", "."],
                ["√", "x²", "^", "=", "π"]
            ]

        for row_index, row in enumerate(buttons):

            for col_index, value in enumerate(row):

                self.create_button(
                    value,
                    row_index,
                    col_index
                )

    # ======================================================
    # BUTTON CREATION
    # ======================================================

    def create_button(self, value, row, column):

        if value == "=":

            fg = self.accent_color
            hover = self.accent_hover
            text_color = "#082116"

        elif value == "AC":

            fg = self.danger_color
            hover = self.danger_hover
            text_color = self.text_color

        elif value in [
            "÷", "×", "−", "+", "%", "DEL",
            "^", "(", ")", "√", "∛x", "x²",
            "x³", "x!", "1/x", "sin", "cos",
            "tan", "log", "ln", "π", "e"
        ]:

            fg = self.operator_color
            hover = self.operator_hover
            text_color = self.text_color

        else:

            fg = self.display_color
            hover = self.operator_hover
            text_color = self.text_color

        button = ctk.CTkButton(
            self.button_frame,
            text=value,
            font=("Segoe UI", 17, "bold"),
            fg_color=fg,
            hover_color=hover,
            text_color=text_color,
            corner_radius=10,
            command=lambda v=value: self.button_click(v)
        )

        button.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=4,
            pady=4
        )

    # ======================================================
    # HISTORY INTERFACE
    # ======================================================

    def build_history_panel(self):

        header = ctk.CTkFrame(
            self.history_panel,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=18,
            pady=(20, 10)
        )

        title = ctk.CTkLabel(
            header,
            text="CALCULATION HISTORY",
            font=("Segoe UI", 17, "bold"),
            text_color=self.text_color
        )

        title.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            header,
            text="Your previous calculations",
            font=("Segoe UI", 11),
            text_color=self.secondary_text
        )

        subtitle.pack(
            anchor="w",
            pady=(3, 0)
        )

        self.history_container = ctk.CTkScrollableFrame(
            self.history_panel,
            fg_color="transparent",
            scrollbar_button_color=self.operator_color,
            scrollbar_button_hover_color=self.operator_hover
        )

        self.history_container.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=8
        )

        clear_button = ctk.CTkButton(
            self.history_panel,
            text="CLEAR HISTORY",
            height=38,
            fg_color=self.danger_color,
            hover_color=self.danger_hover,
            text_color=self.text_color,
            command=self.clear_history
        )

        clear_button.pack(
            fill="x",
            padx=18,
            pady=(8, 18)
        )

        self.refresh_history()

    def refresh_history(self):

        for widget in self.history_container.winfo_children():
            widget.destroy()

        if not self.history:

            empty_label = ctk.CTkLabel(
                self.history_container,
                text="No calculations yet.\n\nYour history will appear here.",
                font=("Segoe UI", 12),
                text_color=self.secondary_text,
                justify="center"
            )

            empty_label.pack(
                padx=10,
                pady=30
            )

            return

        for entry in self.history:

            card = ctk.CTkFrame(
                self.history_container,
                fg_color=self.display_color,
                corner_radius=10
            )

            card.pack(
                fill="x",
                padx=3,
                pady=5
            )

            expression_label = ctk.CTkLabel(
                card,
                text=entry["expression"],
                font=("Segoe UI", 12),
                text_color=self.secondary_text,
                anchor="w"
            )

            expression_label.pack(
                fill="x",
                padx=12,
                pady=(9, 2)
            )

            result_label = ctk.CTkLabel(
                card,
                text="= " + str(entry["result"]),
                font=("Segoe UI", 16, "bold"),
                text_color=self.accent_color,
                anchor="w"
            )

            result_label.pack(
                fill="x",
                padx=12,
                pady=(2, 9)
            )

            for widget in (
                card,
                expression_label,
                result_label
            ):

                widget.bind(
                    "<Button-1>",
                    lambda event, e=entry["expression"]:
                    self.reuse_history(e)
                )

    def reuse_history(self, expression):

        self.expression = expression
        self.result = ""

        self.update_display()

    # ======================================================
    # THEME SWITCHING
    # ======================================================

    def toggle_theme(self):

        self.light_mode = not self.light_mode

        ctk.set_appearance_mode(
            "light" if self.light_mode else "dark"
        )

        self.set_colors()
        self.build_ui()

    # ======================================================
    # SCIENTIFIC MODE
    # ======================================================

    def toggle_scientific(self):

        self.scientific_mode = not self.scientific_mode

        self.build_ui()

    # ======================================================
    # BUTTON ACTIONS
    # ======================================================

    def button_click(self, value):

        if value == "AC":

            self.expression = ""
            self.result = ""

        elif value == "DEL":

            self.expression = self.expression[:-1]
            self.result = ""

        elif value == "=":

            self.calculate()
            return

        elif value == "π":

            self.expression += "pi"

        elif value == "e":

            self.expression += "e"

        elif value == "÷":

            self.expression += "/"

        elif value == "×":

            self.expression += "*"

        elif value == "−":

            self.expression += "-"

        elif value == "^":

            self.expression += "**"

        elif value == "√":

            self.expression += "sqrt("

        elif value == "∛x":

            self.expression += "cbrt("

        elif value == "x²":

            self.expression += "**2"

        elif value == "x³":

            self.expression += "**3"

        elif value == "x!":

            self.expression += "factorial("

        elif value == "1/x":

            self.expression += "1/("

        elif value in [
            "sin", "cos", "tan", "log", "ln"
        ]:

            self.expression += value + "("

        else:

            self.expression += value

        self.result = ""
        self.update_display()

    # ======================================================
    # SAFE MATHEMATICAL EVALUATOR
    # ======================================================

    def safe_evaluate(self, expression):

        allowed_operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos
        }

        allowed_functions = {
            "sqrt": math.sqrt,
            "cbrt": lambda x: math.copysign(
                abs(x) ** (1 / 3), x
            ),
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "log": math.log10,
            "ln": math.log,
            "factorial": math.factorial
        }

        allowed_names = {
            "pi": math.pi,
            "e": math.e
        }

        def evaluate(node):

            if isinstance(node, ast.Constant):

                if (
                    isinstance(node.value, (int, float))
                    and not isinstance(node.value, bool)
                ):
                    return node.value

                raise ValueError("Invalid value")

            elif isinstance(node, ast.BinOp):

                operator_type = type(node.op)

                if operator_type not in allowed_operators:
                    raise ValueError("Invalid operator")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if operator_type == ast.Pow and abs(right) > 1000:
                    raise ValueError("Exponent too large")

                result = allowed_operators[operator_type](
                    left, right
                )

                if isinstance(result, complex):
                    raise ValueError(
                        "Complex results are not supported"
                    )

                if isinstance(result, (int, float)):
                    if not math.isfinite(result):
                        raise ValueError("Result is too large")

                return result

            elif isinstance(node, ast.UnaryOp):

                operator_type = type(node.op)

                if operator_type not in allowed_operators:
                    raise ValueError("Invalid unary operator")

                return allowed_operators[operator_type](
                    evaluate(node.operand)
                )

            elif isinstance(node, ast.Name):

                if node.id not in allowed_names:
                    raise ValueError("Unknown constant")

                return allowed_names[node.id]

            elif isinstance(node, ast.Call):

                if not isinstance(node.func, ast.Name):
                    raise ValueError("Invalid function")

                function_name = node.func.id

                if function_name not in allowed_functions:
                    raise ValueError("Unknown function")

                if len(node.args) != 1 or node.keywords:
                    raise ValueError("Invalid function arguments")

                argument = evaluate(node.args[0])

                if function_name == "factorial":

                    if not isinstance(argument, int) or argument < 0:
                        raise ValueError(
                            "Factorial requires a non-negative integer"
                        )

                    if argument > 170:
                        raise ValueError("Number too large")

                return allowed_functions[function_name](argument)

            else:

                raise ValueError("Invalid expression")

        tree = ast.parse(expression, mode="eval")

        return evaluate(tree.body)

    # ======================================================
    # CALCULATION
    # ======================================================

    def calculate(self):

        if not self.expression.strip():

            self.result = "Enter an expression"
            self.update_display()
            return

        try:

            expression_to_calculate = self.expression

            result = self.safe_evaluate(
                expression_to_calculate
            )

            if isinstance(result, float):

                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)

            self.result = str(result)

            self.save_history(
                expression_to_calculate,
                self.result
            )

            self.history.insert(
                0,
                {
                    "expression": expression_to_calculate,
                    "result": self.result
                }
            )

            self.history = self.history[:100]

            self.refresh_history()
            self.update_display()

        except ZeroDivisionError:

            self.result = "Cannot divide by zero"
            self.update_display()

        except SyntaxError:

            self.result = "Invalid expression"
            self.update_display()

        except ValueError as error:

            self.result = str(error)
            self.update_display()

        except OverflowError:

            self.result = "Number too large"
            self.update_display()

        except Exception:

            self.result = "Invalid calculation"
            self.update_display()

    # ======================================================
    # DISPLAY UPDATE
    # ======================================================

    def update_display(self):

        if hasattr(self, "expression_label"):

            self.expression_label.configure(
                text=self.expression or "0"
            )

        if hasattr(self, "result_label"):

            self.result_label.configure(
                text=self.result
            )

    # ======================================================
    # KEYBOARD SUPPORT
    # ======================================================

    def handle_keyboard(self, event):

        char = event.char

        if char and char in "0123456789.+-%()*/":

            self.expression += char
            self.result = ""

        elif char == "-":

            self.expression += "-"
            self.result = ""

        elif event.keysym == "Return":

            self.calculate()
            return

        elif event.keysym == "BackSpace":

            self.expression = self.expression[:-1]
            self.result = ""

        elif event.keysym == "Escape":

            self.expression = ""
            self.result = ""

        else:

            return

        self.update_display()


# ==========================================================
# APPLICATION START
# ==========================================================

if __name__ == "__main__":

    root = ctk.CTk()
    app = Calcify(root)
    root.mainloop()
