"""
Self-Assessment Answers:
1. A pandas Series is a 1-dimensional labeled array holding a single column of data, whereas a pandas DataFrame is a 2-dimensional labeled tabular data structure with rows and columns.
2. df.loc[] accesses rows and columns by label names, whereas df.iloc[] accesses rows and columns by integer index position.
3. Hardcoding row counts makes code brittle and inaccurate if the underlying dataset changes or is filtered; dynamic methods like len(df) or df.shape automatically reflect the correct number of rows.
"""

import pandas as pd

# Exercise 1: Load dataset
df = pd.read_csv('data/retail_sales.csv')

# Exercise 2: Filter South region
south_df = df[df['region'] == 'South']
print(south_df)

# Exercise 3: Top 5 by revenue
top5_revenue = df.sort_values(by='revenue', ascending=False).head(5)
print(top5_revenue)

# Exercise 4: Two-condition filter (big_south)
big_south = df[(df['region'] == 'South') & (df['revenue'] > 100)]
print(big_south)

# Exercise 5: Add per_unit column and print mean
df['per_unit'] = df['revenue'] / df['quantity']
print(df['per_unit'].mean())

# Exercise 6: Print region unique & value_counts
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7: Select region, product, revenue subset and print shape
subset_df = df[['region', 'product', 'revenue']]
print(subset_df.shape)

# Exercise 8: Save to explored.csv
df.to_csv('data/explored.csv', index=False)
