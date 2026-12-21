"""Program 66: Min-max normalization."""

import numpy as np
values = np.array([10, 20, 30, 40, 50], dtype=float)
normalized = (values - values.min()) / (values.max() - values.min())
print(normalized)
