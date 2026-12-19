
import ast
import traceback

def explain_error(error):
    explanations = {
        "SyntaxError": "There is a mistake in Python syntax.",
        "IndentationError": "Check the spaces and indentation.",
        "NameError": "A variable or function name is not defined.",
        "TypeError": "You are using an incorrect data type.",
        "ValueError": "The value provided is not valid.",
        "IndexError": "You are accessing an index that does not exist.",
        "KeyError": "The requested dictionary key was not found.",
        "ZeroDivisionError": "Division by zero is not allowed.",
        "AttributeError": "The object does not have this attribute.",
        "ImportError": "Check the imported module or name."
    }

    error_type = type(error).__name__

    print("\n ERROR DETAILS")
    print("Type:", error_type)
    print("Message:", error)

    if hasattr(error, "lineno") and error.lineno:
        print("Line:", error.lineno)

    print("\n EXPLANATION")
    print(explanations.get(
        error_type,
        "Check the error message and review your code."
    ))

    print("\n SUGGESTION")
    if error_type == "SyntaxError":
        print("Check colons, brackets, quotes and spelling.")
    elif error_type == "NameError":
        print("Define the variable before using it.")
    elif error_type == "IndentationError":
        print("Use consistent indentation.")
    elif error_type == "ZeroDivisionError":
        print("Make sure the denominator is not zero.")
    else:
        print("Review the error message and correct the code.")


def main():
    print("=" * 45)
    print("       AI CODE ERROR EXPLAINER")
    print("             VERSION 2.0")
    print("=" * 45)

    print("\nEnter your Python code below.")
    print("Type END on a new line to finish.\n")

    lines = []

    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    code = "\n".join(lines)

    if not code.strip():
        print("No code entered!")
        return

    print("\nChecking your code...")

    # Step 1: Check syntax
    try:
        ast.parse(code)
        compiled_code = compile(code, "<user_code>", "exec")

        print("\nSUCCESS: No syntax errors found!")
        print("Automatically executing your code...\n")

    except (SyntaxError, IndentationError) as error:
        explain_error(error)
        print("\nExecution stopped because of a syntax error.")
        return

    # Step 2: Execute automatically
    try:
        exec(compiled_code, {"__name__": "__main__"})
        print("\nSUCCESS: Code executed without errors!")

    except Exception as error:
        explain_error(error)
        print("\nCode contains a runtime error.")


if __name__ == "__main__":
    main()
