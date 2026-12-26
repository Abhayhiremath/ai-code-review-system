from flask import Flask, request, jsonify
from flask_cors import CORS
import ast

app = Flask(__name__)
CORS(app)

# -----------------------------------
# AI CHAT API
# -----------------------------------

@app.route("/ask-ai", methods=["POST"])
def ask_ai():

    try:

        data = request.json
        question = data.get("question", "").lower()

        # -----------------------------------
        # AI RESPONSES
        # -----------------------------------

        if "missing :" in question or "colon" in question:

            answer = (
                "In Python, ':' is required after statements like "
                "'if', 'else', 'for', 'while', and function definitions."
            )

        elif "indentation" in question:

            answer = (
                "Python uses indentation to define blocks of code."
            )

        elif "function" in question:

            answer = (
                "Functions are reusable blocks of code created using 'def'."
            )

        elif "loop" in question:

            answer = (
                "Loops help repeat tasks using for-loop or while-loop."
            )

        elif "syntax error" in question:

            answer = (
                "Syntax errors happen when Python rules are not followed correctly."
            )

        else:

            answer = (
                "AI Assistant is working correctly."
            )

        return jsonify({
            "status": "success",
            "answer": answer
        })

    except Exception as e:

        return jsonify({
            "status": "error",
            "answer": str(e)
        })

# -----------------------------------
# AUTO FIX FUNCTION
# -----------------------------------

def auto_fix_code(code):

    lines = code.split("\n")
    fixed = []

    indent_stack = [0]

    for line in lines:

        stripped = line.strip()

        if not stripped:
            fixed.append("")
            continue

        # -----------------------------------
        # FIX MISSING :
        # -----------------------------------

        keywords = ["def ", "if ", "elif ", "else", "for ", "while "]

        for key in keywords:

            if stripped.startswith(key):

                if not stripped.endswith(":"):

                    if ":" in stripped:
                        break

                    stripped += ":"

        current_indent = indent_stack[-1]

        # -----------------------------------
        # HANDLE ONE-LINE IF
        # -----------------------------------

        if stripped.startswith("if ") and ":" in stripped:

            parts = stripped.split(":", 1)

            condition = parts[0].strip() + ":"
            remaining = parts[1].strip()

            fixed.append("    " * current_indent + condition)

            if remaining:
                fixed.append("    " * (current_indent + 1) + remaining)

            indent_stack.append(current_indent + 1)

            continue

        # -----------------------------------
        # HANDLE ONE-LINE ELSE
        # -----------------------------------

        if stripped.startswith("else:") and "print" in stripped:

            if len(indent_stack) > 1:
                current_indent = indent_stack[-2]

            fixed.append("    " * current_indent + "else:")

            remaining = stripped.split(":", 1)[1].strip()

            if remaining:
                fixed.append("    " * (current_indent + 1) + remaining)

            continue

        # -----------------------------------
        # HANDLE NORMAL ELSE
        # -----------------------------------

        if stripped == "else:":

            if len(indent_stack) > 1:
                current_indent = indent_stack[-2]

            fixed.append("    " * current_indent + "else:")

            indent_stack.append(current_indent + 1)

            continue

        # -----------------------------------
        # NORMAL LINE
        # -----------------------------------

        fixed.append("    " * current_indent + stripped)

        # -----------------------------------
        # TRACK BLOCKS
        # -----------------------------------

        if stripped.endswith(":"):
            indent_stack.append(current_indent + 1)

    return "\n".join(fixed)

# -----------------------------------
# REVIEW API
# -----------------------------------

@app.route("/review", methods=["POST"])
def review_code():

    data = request.json
    code = data.get("code", "")

    suggestions = []
    positive_feedback = []

    try:

        # -----------------------------------
        # SYNTAX CHECK
        # -----------------------------------

        ast.parse(code)

        # -----------------------------------
        # POSITIVE FEEDBACK
        # -----------------------------------

        if "==" in code and "if" in code:
            positive_feedback.append("👉 Good conditional usage detected")

        if "def " in code:
            positive_feedback.append("👉 Function usage detected")

        # -----------------------------------
        # FINAL RESPONSE
        # -----------------------------------

        return jsonify({
            "status": "success",
            "quality": "✅ Good Code",
            "suggestions": positive_feedback,
            "fixed_code": code
        })

    except SyntaxError as e:

        error_line = e.lineno

        # -----------------------------------
        # ERROR SUGGESTIONS
        # -----------------------------------

        if "expected ':'" in str(e):
            suggestions.append("👉 Missing ':' in statement")

        if "expected an indented block" in str(e):
            suggestions.append("👉 Indentation missing after ':'")

        if "invalid syntax" in str(e):
            suggestions.append("👉 Invalid Python syntax detected")

        suggestions.append("👉 Avoid writing logic in one line")
        suggestions.append("👉 Add comments to improve readability")

        # -----------------------------------
        # AUTO FIX
        # -----------------------------------

        fixed_code = auto_fix_code(code)

        return jsonify({
            "status": "error",
            "quality": "❌ Bad Code",
            "message": f"❌ Error at line {error_line}: {e.msg}",
            "suggestions": suggestions,
            "fixed_code": fixed_code
        })

# -----------------------------------
# RUN SERVER
# -----------------------------------

if __name__ == "__main__":
    app.run(debug=True)