"""Program 76: Shape and reshape."""

import numpy as np
arr = np.arange(1, 7)
print('Original shape:', arr.shape)
print('Reshaped:\n', arr.reshape(2, 3))
