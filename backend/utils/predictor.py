import os
import pickle

# ======================================
# LOAD MODEL + VECTORIZER
# ======================================

base_path = os.path.dirname(__file__)

model_path = os.path.join(
    base_path,
    "../models/saved_models/random_forest.pkl"
)

vectorizer_path = os.path.join(
    base_path,
    "../models/vectorizer.pkl"
)

# OPTIONAL ML LOAD
try:
    model = pickle.load(open(model_path, "rb"))
    vectorizer = pickle.load(open(vectorizer_path, "rb"))
except:
    model = None
    vectorizer = None


# ======================================
# SYNTAX CHECK
# ======================================

def check_syntax(code):

    try:
        compile(code, "<string>", "exec")
        return None

    except SyntaxError as e:

        return {
            "line": e.lineno,
            "error": e.msg
        }


# ======================================
# GENERATE SUGGESTIONS
# ======================================

def generate_suggestions(code):

    suggestions = []

    lines = code.split("\n")

    keywords = [
        "def ",
        "if ",
        "elif ",
        "else",
        "for ",
        "while ",
        "class "
    ]

    for i, line in enumerate(lines):

        stripped = line.strip()

        # --------------------------------
        # Missing colon
        # --------------------------------

        if any(stripped.startswith(k) for k in keywords):

            if not stripped.endswith(":"):

                suggestions.append(
                    "Missing ':' in statement"
                )

        # --------------------------------
        # One-line logic
        # --------------------------------

        if ":" in stripped and (
            "print(" in stripped
            or "return " in stripped
        ):

            suggestions.append(
                "Avoid writing logic in one line"
            )

        # --------------------------------
        # Indentation issue
        # --------------------------------

        if i > 0:

            prev = lines[i - 1].strip()

            if prev.endswith(":"):

                if not line.startswith("    "):

                    suggestions.append(
                        "Indentation missing after ':'"
                    )

        # --------------------------------
        # Long line
        # --------------------------------

        if len(line) > 80:

            suggestions.append(
                "Line too long — break into multiple lines"
            )

    # --------------------------------
    # No comments
    # --------------------------------

    if "#" not in code:

        suggestions.append(
            "Add comments to improve readability"
        )

    return list(set(suggestions))


# ======================================
# AUTO FIXER
# ======================================

def auto_fix_code(code):

    lines = code.split("\n")

    fixed_lines = []

    indent_level = 0

    control_keywords = [
        "def ",
        "if ",
        "elif ",
        "else",
        "for ",
        "while ",
        "class "
    ]

    for line in lines:

        stripped = line.strip()

        if not stripped:

            fixed_lines.append("")
            continue

        # --------------------------------
        # FIX MISSING COLON
        # --------------------------------

        first_word = stripped.split()[0] if stripped.split() else ""

        if any(
            stripped.startswith(k)
            for k in control_keywords
        ):

            if ":" not in stripped:

                stripped += ":"

        # --------------------------------
        # HANDLE ONE-LINE STATEMENTS
        # --------------------------------

        if ":" in stripped:

            left, right = stripped.split(":", 1)

            left = left.strip()
            right = right.strip()

            # --------------------------------
            # CONTROL STATEMENT
            # --------------------------------

            if any(
                left.startswith(k.strip())
                for k in control_keywords
            ):

                # FIX ELSE ALIGNMENT
                if (
                    left.startswith("else")
                    or left.startswith("elif")
                ):

                    indent_level -= 1

                    if indent_level < 0:
                        indent_level = 0

                # ADD CONTROL LINE
                fixed_lines.append(
                    "    " * indent_level + left + ":"
                )

                # ADD BODY
                if right:

                    fixed_lines.append(
                        "    " * (indent_level + 1)
                        + right
                    )

                # INCREASE INDENT
                indent_level += 1

                continue

        # --------------------------------
        # REMOVE EXTRA ':' FROM print
        # --------------------------------

        if (
            stripped.endswith(":")
            and (
                stripped.startswith("print(")
                or stripped.startswith("return ")
            )
        ):

            stripped = stripped[:-1]

        # --------------------------------
        # NORMAL LINE
        # --------------------------------

        fixed_lines.append(
            "    " * indent_level + stripped
        )

    fixed_code = "\n".join(fixed_lines)

    if not fixed_code.startswith("# Improved Code"):

        fixed_code = "# Improved Code\n\n" + fixed_code

    return fixed_code


# ======================================
# MAIN REVIEW FUNCTION
# ======================================

def review_code(code):

    # --------------------------------
    # STEP 1 → CHECK SYNTAX
    # --------------------------------

    syntax_error = check_syntax(code)

    if syntax_error:

        return {
            "status": "error",

            "message":
                f"❌ Error at line "
                f"{syntax_error['line']}: "
                f"{syntax_error['error']}",

            "line": syntax_error["line"],

            "suggestions":
                generate_suggestions(code),

            "fixed_code":
                auto_fix_code(code)
        }

    # --------------------------------
    # STEP 2 → RULE CHECKS
    # --------------------------------

    suggestions = generate_suggestions(code)

    if suggestions:

        return {
            "status": "success",

            "quality":
                "⚠ Needs Improvement",

            "suggestions":
                suggestions,

            "fixed_code":
                auto_fix_code(code)
        }

    # --------------------------------
    # STEP 3 → CLEAN CODE
    # --------------------------------

    return {
        "status": "success",

        "quality":
            "✅ Good Code",

        "suggestions": []
    }