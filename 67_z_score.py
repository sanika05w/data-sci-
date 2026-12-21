"""Program 67: Calculate z-scores."""

import numpy as np
values = np.array([10, 12, 14, 16, 18], dtype=float)
z_scores = (values - values.mean()) / values.std()
print(z_scores)
