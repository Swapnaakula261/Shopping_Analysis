# importing modules
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Reading data of shopping behaviour analysis by adding that file entire path
data=pd.read_csv('/Users/swapna/Desktop/Final_project/shopping_behavior_updated.csv')

# checking basic view
print("table columns headings")
print(data.columns)

print("Display first 5 rows of the dataset")
print(data.head())

print("Display last 5 rows of the dataset")
print(data.tail())

print('Show column names, data types, and non-null counts')
print(data.info())

print("Summary statistics for numerical columns")
print(data.describe())

# Checking any missing or null values in columns
print(data.isnull().sum())

# checking duplicated values
print("Number of duplicated rows: ",data.duplicated().sum())

# Renaming columns according to snake casing for better readability and documentation
data.columns=data.columns.str.lower()
data.columns=data.columns.str.replace(' ','_')
print(data.columns)


#Removing spelling errors from data
categorical_cols = data.select_dtypes(include='object').columns
print(categorical_cols)

# checking categories
for col in categorical_cols:
    print(f"\n--- {col} ---")
    data[col] = data[col].astype(str).str.strip().str.title()
    print(data[col].unique())








