"""Program 89: Find and remove duplicates."""

import pandas as pd
df = pd.DataFrame({'Name': ['Asha', 'Ravi', 'Asha'], 'Marks': [85, 78, 85]})
print('Duplicate rows:\n', df[df.duplicated()])
print('Without duplicates:\n', df.drop_duplicates())
