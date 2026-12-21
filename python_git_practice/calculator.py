def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b

print(add(10, 20))
print(subtract(20, 5))
print(multiply(5, 5))
print(divide(10,5))