"""Program 87: Filter DataFrame rows."""

import pandas as pd
df = pd.DataFrame({'Name': ['Asha', 'Ravi', 'Mina'], 'Marks': [85, 58, 92]})
print(df[df['Marks'] >= 60])
