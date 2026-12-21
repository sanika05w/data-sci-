"""Program 86: Select DataFrame columns."""

import pandas as pd
df = pd.DataFrame({'Name': ['Asha', 'Ravi'], 'Age': [20, 21], 'Marks': [85, 78]})
print(df['Name'])
print(df[['Name', 'Marks']])
