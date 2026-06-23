import pandas as pd

df = pd.read_csv('C:/Users/PAWAN MADUSHANKA/OneDrive/Desktop/ML_practicles/csv/student_data.csv')
print("Display few rows: ")
print(df.head())
print()

print('About Data:',df.info())
print()
print('Column Names:',df.columns)

print('Description: ',df.describe())
print('Number fo rows and columns: ',df.shape)
print()

df=df.drop_duplicates(subset=['Student_ID'],keep='first')
print("Duplicates removed")
print()
print(df)

