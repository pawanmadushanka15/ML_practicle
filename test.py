import pandas as pd

df = pd.read_csv('student_data.csv')
print("Display few rows: ")
print(df)
print()

print('Description: ',df.describe())
print()
print('Number of rows and columns: ',df.shape)

print()
df.drop_duplicates(inplace=True)

df = df.drop_duplicates(subset = ['Student_ID'],keep='first')

#fix inconsistent formatting
df['Gender'] = df['Gender'].str.lower().str.strip()
gender_map = {'male':'Male', 'female':'Female', 'f': 'Female','m': 'Male'}
df['Gender'] = df['Gender'].map(gender_map)
print("Formatting standarized.")
print(df)
print()

#fix incorrect data types
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
print(df)
print()

#convert to numeric and coerce - if conversion fails,force to mark the value as missing (NaN).
import numpy as np
df['Department'] = df['Department'].replace('0',np.nan)
print("Data types corrected.")
print(df)
print()

#fill missing values
df['Age'] = df['Age'].fillna(30)
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean())
df['Department'] = df['Department'].fillna(df['Department'].mode()[0])
#fillna - "Fill missing values." It replaces NaN with another value.
#mode()[0] - first mode value
print("Missing values handled")
print(df)
print()

#handle noisy data
df['Department'] = df['Department'].replace('Computer Since','Computer Science')
print("Noisy data cleaned.")
print(df)
print()

#Define the salary limit
upper_limit = 60000
lower_limit = 30000

#cap salary values
df['Salary'] = np.where(
    df['Salary']>upper_limit,
    upper_limit,
    np.where(
        df['Salary']<lower_limit,
        lower_limit,
        df['Salary']
    )
)
print(df)
print()