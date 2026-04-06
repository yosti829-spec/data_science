#Create a CLI-based calculator using functions

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: any number  Cannot divide by zero."
    else:
        return a / b



print("Simple CLI Calculator\n")
print("+. Add")
print("-. Subtract")
print("*. Multiply")
print("/. Divide")

operator = input("Choose an operation (+,-,*,/): ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if operator == '+':
    result = add(num1, num2)
elif operator == '-':
    result = subtract(num1, num2)
elif operator == '*':
    result = multiply(num1, num2)
elif operator == '/':
    result = divide(num1, num2)
else:
    result = "Invalid operator."

print("Result:", result)