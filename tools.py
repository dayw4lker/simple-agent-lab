def calculate(expression: str) -> str:
    allowed_chars = "0123456789+-*/(). "
    if any(char not in allowed_chars for char in expression):
        return "Tool error: expression contains invalid characters."
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return f"Result: {result}"
    except Exception as exc:
        return f"Tool error: {exc}"
