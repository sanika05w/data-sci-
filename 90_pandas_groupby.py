"""Program 90: GroupBy and aggregate."""

import pandas as pd
df = pd.DataFrame({'Department': ['IT', 'HR', 'IT', 'HR'], 'Salary': [40000, 35000, 50000, 38000]})
print(df.groupby('Department')['Salary'].mean())
