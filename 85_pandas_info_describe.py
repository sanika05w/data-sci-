"""Program 85: DataFrame info and summary."""

import pandas as pd
df = pd.DataFrame({'age': [20, 21, 22, 23], 'score': [75, 80, 88, 92]})
df.info()
print(df.describe())
