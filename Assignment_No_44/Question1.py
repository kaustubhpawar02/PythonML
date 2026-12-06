"""Q1: Create a DataFrame for student marks and print basic information like shape, columns, and
data types.
data = {
'Name': ['Amit', 'Sagar', 'Pooja'],
'Math': [85, 90, 78],
'Science': [92, 88, 80],
'English': [75, 85, 82]
}"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'Name' : ['Amit','Sagar','Pooja'],
    'Math': [85, 90, 78],
    'Science': [92, 88, 80],
    'English': [75, 85, 82]

}

df = pd.DataFrame(data)

print("Student DataFrame :")
print(df)

print("\nShape",df.shape)

print("\nColumns :",df.columns)

print("\nData Types :")
print(df.dtypes)