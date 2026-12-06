"""Q4. Display students who scored more than 85 in Science"""

from Question1 import df

result  = df[df['Science'] > 85]
print(result)
