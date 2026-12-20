"""Program 07: Calculate simple interest."""

principal = float(input('Principal: '))
rate = float(input('Annual rate (%): '))
time = float(input('Time in years: '))
print('Simple interest:', principal * rate * time / 100)
