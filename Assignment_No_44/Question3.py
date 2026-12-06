"""Q3. Add a new column 'Total' as the sum of all subject marks"""

from Question1 import df

df['Total'] = df['Math'] + df['Science'] + df['English']

print(df)
