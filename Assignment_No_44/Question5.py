"""Q5. Replace 'Pooja' with 'Puja' in the Name column"""

from Question1 import df

df['Name'] = df['Name'].replace('Pooja','Puja')
print(df)
