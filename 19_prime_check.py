"""Program 19: Check prime number."""

n = int(input('Enter an integer: '))
is_prime = n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))
print('Prime' if is_prime else 'Not prime')
