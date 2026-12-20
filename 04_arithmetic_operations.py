"""Program 04: Basic arithmetic operations."""

a = float(input('First number: '))
b = float(input('Second number: '))
print('Addition:', a + b)
print('Subtraction:', a - b)
print('Multiplication:', a * b)
print('Division:', a / b if b != 0 else 'Cannot divide by zero')
