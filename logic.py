def add(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):	
        raise ValueError("Аргументи мають бути числами")
    return a + b