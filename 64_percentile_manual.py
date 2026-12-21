"""Program 64: Find a percentile."""

import numpy as np
values = [10, 20, 30, 40, 50, 60]
print('25th percentile:', np.percentile(values, 25))
print('75th percentile:', np.percentile(values, 75))
