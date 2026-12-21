"""Program 68: Correlation."""

import numpy as np
hours = [1, 2, 3, 4, 5]
scores = [50, 55, 65, 70, 80]
print('Correlation:', np.corrcoef(hours, scores)[0, 1])
