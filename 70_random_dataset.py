"""Program 70: Create a sample dataset."""

import numpy as np
rng = np.random.default_rng(42)
data = rng.integers(1, 101, size=10)
print('Sample values:', data)
print('Mean:', data.mean())
