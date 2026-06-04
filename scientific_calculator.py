"""
🔬 Scientific Calculator — A fun, colorful GUI for students
Built with CustomTkinter for a modern aesthetic
"""

import customtkinter as ctk
import math

# ────────────────────────────────────────────────────────────
# Theme & Color Palette — Warm Coral / Mint / Lavender
# ────────────────────────────────────────────────────────────
BG_MAIN       = "#FFF5F0"        # Warm cream background
BG_DISPLAY    = "#FFFFFF"        # White display area
TEXT_EXPR     = "#9B8EA8"        # Lavender for expression history
TEXT_RESULT   = "#2D2D3F"        # Dark indigo for result
BTN_NUMBER    = "#FDFDFD"        # Off-white number buttons
BTN_NUMBER_H  = "#F0EAFF"        # Lavender hover for numbers
BTN_OPERATOR  = "#FFB088"        # Coral operators
BTN_OPERATOR_H= "#FF9466"        # Deeper coral hover
BTN_SCIENCE   = "#B8F0E0"        # Mint science buttons
BTN_SCIENCE_H = "#8DE8CA"        # Deeper mint hover
BTN_EQUALS    = "#FF7A5C"        # Vibrant coral equals
BTN_EQUALS_H  = "#FF5E3A"        # Deep coral hover
BTN_CLEAR     = "#E8D5FF"        # Soft lavender clear/del
BTN_CLEAR_H   = "#D4B8FF"        # Deeper lavender hover
BTN_TEXT_DARK  = "#2D2D3F"       # Dark text
BTN_TEXT_LIGHT = "#FFFFFF"       # Light text
BORDER_COLOR   = "#E8E0F0"      # Subtle lavender border

FONT_FAMILY   = "Segoe UI"
FONT_DISPLAY  = (FONT_FAMILY, 36, "bold")
FONT_EXPR     = (FONT_FAMILY, 14)
FONT_BTN      = (FONT_FAMILY, 16, "bold")
FONT_BTN_SM   = (FONT_FAMILY, 13, "bold")


class ScientificCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ── Window setup ─────────────────────────────────
        self.title("🔬 Scientific Calculator")
        self.geometry("420x700")
        self.resizable(False, False)
        self.configure(fg_color=BG_MAIN)

        ctk.set_appearance_mode("light")

        self.expression = ""
        self.display_expression = ""
        self.ans = 0  # last answer

        self._build_ui()

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  UI Construction
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def _build_ui(self):
        # ── Display ──────────────────────────────────────
        display_frame = ctk.CTkFrame(self, fg_color=BG_DISPLAY, corner_radius=20,
                                      border_width=2, border_color=BORDER_COLOR)
        display_frame.pack(padx=16, pady=(20, 10), fill="x", ipady=12)

        self.expr_label = ctk.CTkLabel(display_frame, text="", font=FONT_EXPR,
                                        text_color=TEXT_EXPR, anchor="e")
        self.expr_label.pack(fill="x", padx=20, pady=(10, 0))

        self.result_label = ctk.CTkLabel(display_frame, text="0", font=FONT_DISPLAY,
                                          text_color=TEXT_RESULT, anchor="e")
        self.result_label.pack(fill="x", padx=20, pady=(0, 10))

        # ── Button grid ──────────────────────────────────
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(padx=12, pady=8, fill="both", expand=True)

        # Configure uniform grid columns (5 columns)
        for c in range(5):
            btn_frame.columnconfigure(c, weight=1, uniform="btn")

        # Button layout — each tuple: (text, type, action_or_value)
        # Types: "num", "op", "sci", "eq", "clr"
        rows = [
            # Row 0 — top scientific
            [("sin",   "sci"), ("cos",   "sci"), ("tan",   "sci"), ("π",     "sci"), ("e",     "sci")],
            # Row 1 — inverse trig + log
            [("sin⁻¹", "sci"), ("cos⁻¹", "sci"), ("tan⁻¹", "sci"), ("ln",    "sci"), ("log",   "sci")],
            # Row 2 — powers, roots, factorial
            [("x²",   "sci"), ("x³",   "sci"), ("xⁿ",   "sci"), ("√",     "sci"), ("∛",     "sci")],
            # Row 3 — extra + clear
            [("n!",   "sci"), ("|x|",  "sci"), ("1/x",  "sci"), ("DEL",   "clr"), ("AC",    "clr")],
            # Row 4 — numbers + parens
            [("(",    "op"),  (")",    "op"),  ("%",    "op"),  ("±",    "clr"),  ("÷",    "op")],
            # Row 5
            [("7",    "num"), ("8",    "num"), ("9",    "num"), ("×",    "op"),  ("Ans",  "sci")],
            # Row 6
            [("4",    "num"), ("5",    "num"), ("6",    "num"), ("−",    "op"),  ("^",    "op")],
            # Row 7
            [("1",    "num"), ("2",    "num"), ("3",    "num"), ("+",    "op"),  ("=",    "eq")],
            # Row 8
            [("0",    "num", 2), (".",  "num"), ("",    None),  ("",    None),  ("",    None)],
        ]

        for r, row in enumerate(rows):
            col = 0
            for item in row:
                if len(item) == 3:
                    text, btn_type, colspan = item
                else:
                    text, btn_type = item
                    colspan = 1

                if btn_type is None:
                    col += 1
                    continue

                btn = self._make_button(btn_frame, text, btn_type)
                # Special: "=" spans 2 rows
                if text == "=":
                    btn.grid(row=r, column=col, columnspan=colspan, rowspan=2,
                             padx=3, pady=3, sticky="nsew")
                    btn_frame.rowconfigure(r, weight=1, uniform="btn")
                elif text == "0":
                    btn.grid(row=r, column=col, columnspan=colspan,
                             padx=3, pady=3, sticky="nsew")
                    btn_frame.rowconfigure(r, weight=1, uniform="btn")
                else:
                    btn.grid(row=r, column=col, columnspan=colspan,
                             padx=3, pady=3, sticky="nsew")
                    btn_frame.rowconfigure(r, weight=1, uniform="btn")

                col += colspan

    def _make_button(self, parent, text, btn_type):
        """Create a styled button based on its type."""
        styles = {
            "num": (BTN_NUMBER,   BTN_NUMBER_H,   BTN_TEXT_DARK,  FONT_BTN),
            "op":  (BTN_OPERATOR, BTN_OPERATOR_H, BTN_TEXT_LIGHT, FONT_BTN),
            "sci": (BTN_SCIENCE,  BTN_SCIENCE_H,  BTN_TEXT_DARK,  FONT_BTN_SM),
            "eq":  (BTN_EQUALS,   BTN_EQUALS_H,   BTN_TEXT_LIGHT, FONT_BTN),
            "clr": (BTN_CLEAR,    BTN_CLEAR_H,    BTN_TEXT_DARK,  FONT_BTN_SM),
        }
        fg, hover, text_clr, font = styles[btn_type]

        btn = ctk.CTkButton(
            parent,
            text=text,
            font=font,
            fg_color=fg,
            hover_color=hover,
            text_color=text_clr,
            corner_radius=14,
            border_width=0,
            command=lambda t=text: self._on_press(t),
        )
        return btn

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Button Logic
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def _on_press(self, key):
        """Route each button press to the right handler."""
        try:
            if key == "AC":
                self._clear_all()
            elif key == "DEL":
                self._delete_last()
            elif key == "=":
                self._evaluate()
            elif key == "±":
                self._negate()
            elif key in ("sin", "cos", "tan", "sin⁻¹", "cos⁻¹", "tan⁻¹",
                         "ln", "log", "√", "∛", "|x|", "1/x"):
                self._insert_function(key)
            elif key in ("x²", "x³", "xⁿ", "n!"):
                self._insert_power(key)
            elif key == "π":
                self._append("π", str(math.pi))
            elif key == "e":
                self._append("e", str(math.e))
            elif key == "Ans":
                self._append("Ans", str(self.ans))
            elif key == "÷":
                self._append("÷", "/")
            elif key == "×":
                self._append("×", "*")
            elif key == "−":
                self._append("−", "-")
            elif key == "^":
                self._append("^", "**")
            elif key == "%":
                self._append("%", "/100")
            else:
                # Numbers, dot, parentheses
                self._append(key, key)
        except Exception:
            self._show_error()

    def _append(self, display_char, expr_char):
        self.display_expression += display_char
        self.expression += expr_char
        self._update_display(self.display_expression)

    def _clear_all(self):
        self.expression = ""
        self.display_expression = ""
        self.expr_label.configure(text="")
        self.result_label.configure(text="0")

    def _delete_last(self):
        if not self.display_expression:
            return
        # Try to remove multi-char tokens
        tokens = ["sin⁻¹(", "cos⁻¹(", "tan⁻¹(", "sin(", "cos(", "tan(",
                  "ln(", "log(", "√(", "∛(", "Ans"]
        for tok in tokens:
            if self.display_expression.endswith(tok):
                self.display_expression = self.display_expression[:-len(tok)]
                # Rebuild expression from scratch
                self._rebuild_expression()
                self._update_display(self.display_expression)
                return

        self.display_expression = self.display_expression[:-1]
        self.expression = self.expression[:-1]
        self._update_display(self.display_expression if self.display_expression else "0")

    def _rebuild_expression(self):
        """Rebuild internal expression from display expression."""
        d = self.display_expression
        mapping = [
            ("sin⁻¹(", "math.asin(math.radians("),
            ("cos⁻¹(", "math.acos(math.radians("),
            ("tan⁻¹(", "math.atan(math.radians("),
            ("sin(",   "math.sin(math.radians("),
            ("cos(",   "math.cos(math.radians("),
            ("tan(",   "math.tan(math.radians("),
            ("ln(",    "math.log("),
            ("log(",   "math.log10("),
            ("√(",     "math.sqrt("),
            ("∛(",     "("),  # handled differently
            ("Ans",    str(self.ans)),
            ("π",      str(math.pi)),
            ("e",      str(math.e)),
            ("÷",      "/"),
            ("×",      "*"),
            ("−",      "-"),
            ("^",      "**"),
            ("%",      "/100"),
        ]
        expr = d
        for display_tok, expr_tok in mapping:
            expr = expr.replace(display_tok, expr_tok)
        self.expression = expr

    def _insert_function(self, key):
        func_map = {
            "sin":   ("sin(",   "math.sin(math.radians("),
            "cos":   ("cos(",   "math.cos(math.radians("),
            "tan":   ("tan(",   "math.tan(math.radians("),
            "sin⁻¹": ("sin⁻¹(", "math.degrees(math.asin("),
            "cos⁻¹": ("cos⁻¹(", "math.degrees(math.acos("),
            "tan⁻¹": ("tan⁻¹(", "math.degrees(math.atan("),
            "ln":    ("ln(",    "math.log("),
            "log":   ("log(",   "math.log10("),
            "√":     ("√(",     "math.sqrt("),
            "∛":     ("∛(",     "("),   # cube root via ** (1/3)
            "|x|":   ("abs(",   "abs("),
            "1/x":   ("1/(",    "1/("),
        }
        d_tok, e_tok = func_map[key]
        self.display_expression += d_tok
        self.expression += e_tok
        self._update_display(self.display_expression)

    def _insert_power(self, key):
        if key == "x²":
            self._append("²", "**2")
        elif key == "x³":
            self._append("³", "**3")
        elif key == "xⁿ":
            self._append("^(", "**(")
        elif key == "n!":
            # Evaluate current expression as integer, compute factorial
            try:
                val = int(eval(self.expression))
                result = math.factorial(val)
                self.expr_label.configure(text=f"{self.display_expression}!")
                self.display_expression = str(result)
                self.expression = str(result)
                self.ans = result
                self.result_label.configure(text=self._format_result(result))
            except Exception:
                self._show_error()

    def _negate(self):
        if self.expression:
            if self.expression.startswith("-"):
                self.expression = self.expression[1:]
                self.display_expression = self.display_expression[1:]
            else:
                self.expression = "-" + self.expression
                self.display_expression = "-" + self.display_expression
            self._update_display(self.display_expression)

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Evaluation
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def _evaluate(self):
        if not self.expression:
            return
        try:
            expr = self.expression

            # Handle ∛ — cube root: replace (x)**(1/3)
            # The ∛( maps to "(" so we close with )**(1/3)
            # Auto-close open parens for convenience
            open_count = expr.count("(") - expr.count(")")
            expr += ")" * open_count

            # Handle trig functions that need double-closing
            # sin(radians(x)) needs the extra paren
            display_open = self.display_expression.count("(") - self.display_expression.count(")")

            # Cube root post-processing
            if "∛" in self.display_expression:
                # Each ∛( was mapped to "(", we need to add **(1/3)
                expr = self._handle_cube_roots(expr)

            # Trig auto-close: each trig adds extra "(" so close them
            trig_funcs = ["math.sin(math.radians(", "math.cos(math.radians(",
                          "math.tan(math.radians(", "math.degrees(math.asin(",
                          "math.degrees(math.acos(", "math.degrees(math.atan("]
            for tf in trig_funcs:
                count = expr.count(tf)
                # Each trig function introduces an extra open paren
                # We need to ensure there are enough closing parens
                pass  # auto-close handles this

            # Re-count after cube root processing
            open_count = expr.count("(") - expr.count(")")
            expr += ")" * max(open_count, 0)

            result = eval(expr)

            # Round to avoid floating point artifacts
            if isinstance(result, float):
                result = round(result, 10)

            self.ans = result
            self.expr_label.configure(text=self.display_expression + " =")
            self.result_label.configure(text=self._format_result(result))
            self.display_expression = str(result)
            self.expression = str(result)

        except Exception:
            self._show_error()

    def _handle_cube_roots(self, expr):
        """Process cube root expressions."""
        # Simple approach: for each ∛ in the display, find matching pattern
        # ∛( was mapped to "(", so we look for the pattern and apply **(1/3)
        result = expr
        count = self.display_expression.count("∛(")
        for _ in range(count):
            # Find "(" that corresponds to ∛ and wrap it
            idx = result.find("(")
            if idx != -1:
                # Find matching close paren
                depth = 0
                for i in range(idx, len(result)):
                    if result[i] == "(":
                        depth += 1
                    elif result[i] == ")":
                        depth -= 1
                    if depth == 0:
                        result = result[:i+1] + "**(1/3)" + result[i+1:]
                        break
        return result

    def _format_result(self, value):
        """Format the result for display."""
        if isinstance(value, float):
            if value == int(value) and abs(value) < 1e15:
                return str(int(value))
            elif abs(value) > 1e10 or (abs(value) < 1e-6 and value != 0):
                return f"{value:.6e}"
            else:
                formatted = f"{value:.10g}"
                return formatted
        return str(value)

    def _show_error(self):
        self.result_label.configure(text="Error")
        self.expression = ""
        self.display_expression = ""

    def _update_display(self, text):
        self.result_label.configure(text=text if text else "0")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Launch
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

if __name__ == "__main__":
    app = ScientificCalculator()
    app.mainloop()
