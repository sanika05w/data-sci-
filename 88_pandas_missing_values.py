"""Program 88: Find and fill missing values."""

import pandas as pd
df = pd.DataFrame({'Age': [20, None, 22], 'Marks': [80, 75, None]})
print('Missing values:\n', df.isna().sum())
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
print('After filling:\n', df)
