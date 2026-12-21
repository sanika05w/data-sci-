"""Program 84: View first and last rows."""

import pandas as pd
df = pd.DataFrame({'value': range(1, 11)})
print('First five rows:\n', df.head())
print('Last three rows:\n', df.tail(3))
