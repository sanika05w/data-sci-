"""Program 83: Read CSV with Pandas."""

import pandas as pd
# Reads sample_data.csv from the same folder as this script.
df = pd.read_csv('sample_data.csv')
print(df)
