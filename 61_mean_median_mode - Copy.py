"""Program 61: Mean, median and mode."""

from statistics import mean, median, multimode
values = [10, 20, 20, 30, 40]
print('Mean:', mean(values))
print('Median:', median(values))
print('Mode(s):', multimode(values))
