def sanitize_input(expression):
    """
    Sanitizes the input expression to allow only valid mathematical characters.
    """
    valid_chars = "0123456789.+-*/() "
    sanitized_expression = "".join(char for char in expression if char in valid_chars)
    return sanitized_expression

def get_user_input():
    """
    Prompts the user for a mathematical expression and returns it.
    """
    return input("Enter a mathematical expression (or 'quit' to exit): ")

def validate_expression(expression):
    """
    Validates the mathematical expression for basic syntax errors.
    """
    # Check for empty expression after sanitization (if all chars were invalid)
    if not expression.strip():
        return False, "Empty expression after sanitization."

    # Check for unbalanced parentheses
    balance = 0
    for char in expression:
        if char == '(':
            balance += 1
        elif char == ')':
            balance -= 1
        if balance < 0:
            return False, "Unbalanced parentheses."
    if balance != 0:
        return False, "Unbalanced parentheses."

    # Check for consecutive operators (e.g., "++", "**", "//")
    operators = "+-*/"
    for i in range(len(expression) - 1):
        if expression[i] in operators and expression[i+1] in operators:
            return False, "Consecutive operators not allowed."

    # Basic check to ensure expression does not end with an operator
    if expression.strip().endswith(tuple(operators)):
        return False, "Expression cannot end with an operator."

    # Basic check to ensure expression does not start with an operator (except for unary minus/plus)
    if expression.strip().startswith(tuple(operators[2:])): # Check for * or /
        return False, "Expression cannot start with multiplication or division."

    return True, "Expression is valid."

def evaluate_expression(expression):
    """
    Safely evaluates the mathematical expression.
    """
    try:
        # Use a very restricted environment for eval()
        # only allow basic arithmetic operations
        result = eval(expression, {"__builtins__": None}, {})
        return True, result
    except ZeroDivisionError:
        return False, "Error: Division by zero."
    except Exception as e:
        return False, f"Error evaluating expression: {e}"

def display_result(success, result):
    """
    Displays the calculated result or an error message.
    """
    if success:
        print(f"Result: {result}")
    else:
        print(f"Error: {result}")

if __name__ == "__main__":
    print("Simple Calculator. Type 'quit' to exit.")
    while True:
        user_expression = get_user_input()
        if user_expression.lower() == 'quit':
            break

        sanitized_expression = sanitize_input(user_expression)

        is_valid, validation_message = validate_expression(sanitized_expression)
        if not is_valid:
            display_result(False, validation_message)
            continue

        success, calculation_result = evaluate_expression(sanitized_expression)
        display_result(success, calculation_result)
