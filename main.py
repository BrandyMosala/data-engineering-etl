import pandas as pd
import sqlite3

#Readingg csv
df = pd.read_csv("/Users/user/Downloads/sales_data.csv")

print("Extracted data")
print(df.head())

#Check for null values
print(df.isnull().sum())
#Clean and add column
df = df.dropna()
df['Sale_Date'] = pd.to_datetime(df['Sale_Date'])
df['total_price'] = df['Quantity_Sold'] * df['Unit_Price']

print("\nTransformed data:")
print(df.head())

# Load: Save to SQLite database
conn = sqlite3.connect("sales.db")
df.to_sql('sales', conn, if_exists='replace', index=False)

print("\nData loaded to SQLite database.")