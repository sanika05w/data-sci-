"""Program 65: Detect outliers with IQR."""

import numpy as np
values = np.array([10, 12, 13, 14, 15, 16, 18, 100])
q1, q3 = np.percentile(values, [25, 75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print('Outliers:', values[(values < low) | (values > high)])
