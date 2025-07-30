# Pandas
```py
import pandas as pd

df = pd.read_csv("files/aquifer_1.csv")
df['As_mg/l'] = pd.to_numeric(df['As_mg/l'], errors='coerce')
avg_cl = df['Cl_mg/l'].mean()
```
