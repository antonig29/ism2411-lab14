#Reflection
#1) Filling felt most ambiguous. I filled missing data with the mean, but the mean was skewed because of some outliers, so it could possibly not represent a real ordering. I would want to know what caused those data points to be missing before filling them.
#2) yes. I've rewritten the comments that described just what the code did and explained my reasons for making those choices.
#3) The most surprising thing was the maximum value of 9,999, since this increased the mean far above the median. This demonstrated to me that just a few extreme values could skew the average.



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


#Exercise 3: Handle missing values

print("Shape before:", df.shape)

# order_id and order_date identify each order a row without them
#can't be traced and its dropped
df = df.dropna(subset=['order_id', 'order_date'])

# quantity_sold few missing values so I fill
# them to not lose the rows
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())

print("Shape after:", df.shape)
print(df.isnull().sum())


#Exercise 4: Fix types


df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print("Dates that became NaT:", df['order_date'].isna().sum())

df['unit_price'] = (
    df['unit_price']
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)
df['quantity_sold'] = df['quantity_sold'].astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print(df.dtypes)

#Exercise 5: Check duplicates

print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)


#Exercise 6: Describe

print(df.describe())
#1. quantity_sold has a maximum of 9,999 while its median is 3, meaning the mean (11.6) is significantly greater than the median. Business explanation: The person who entered the data entered 9999 as the value when the real value was unknown since a real-life order for paper could not be that high. Therefore, I will delete these values. 
#2. revenue has a minimum of -3268.00 (negative revenue from negative unit prices). Business explanation: These are return values and money returned to the customer, hence they are legitimate values, and I will keep them. 
#3. revenue has a mean of approximately 441 but a median of about 145. Business explanation: This is because there are some very large orders of expensive things like laptops and electronics.

#Exercise 7: Save
df.to_csv('data/clean_sales.csv', index=False)

check = pd.read_csv('data/clean_sales.csv')
check.info()

check = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
check.info()

