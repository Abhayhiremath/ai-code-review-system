def get_ai_response(message):

    msg = message.lower()

    # =========================
    # SYNTAX ERRORS
    # =========================

    if "indentation" in msg:

        return (
            "Python requires proper indentation "
            "after statements like if, for, while, "
            "and function definitions."
        )

    if "colon" in msg or ":" in msg:

        return (
            "Python requires ':' after "
            "if, else, elif, for, while "
            "and function definitions."
        )

    if "syntax" in msg:

        return (
            "Syntax errors happen when Python "
            "cannot understand the structure "
            "of your code."
        )

    # =========================
    # OPTIMIZATION
    # =========================

    if "optimize" in msg:

        return (
            "You can improve performance by "
            "reducing nested loops and using "
            "built-in Python functions."
        )

    if "loop" in msg:

        return (
            "Use list comprehension or optimized "
            "loop conditions for cleaner code."
        )

    # =========================
    # READABILITY
    # =========================

    if "readability" in msg:

        return (
            "Use proper indentation, comments, "
            "meaningful variable names, and "
            "smaller functions."
        )

    # =========================
    # DEFAULT RESPONSE
    # =========================

    return (
        "AI Assistant could not fully understand "
        "your question. Try asking about syntax "
        "errors, optimization, indentation, "
        "loops, or readability."
    )