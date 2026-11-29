#Exercise 1:Inspect

import pandas as pd

df = pd.read_csv('data/messy_sales.csv')

df.info()
print(df.isnull().sum())

#Data issues
#Region has 111 missing values
#quantity sold has 94 missing values and its a float and should be an int
#customerid has 362 missing values


#Exercise 2:Standardize column names

df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())