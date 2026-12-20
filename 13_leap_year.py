"""Program 13: Check leap year."""

year = int(input('Year: '))
is_leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
print('Leap year' if is_leap else 'Not a leap year')
