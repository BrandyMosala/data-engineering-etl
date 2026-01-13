import pandas as pd
import sqlite3

# Connect to the database
conn = sqlite3.connect("sales.db")

# Example SQL query: Total sales per product category
query = """
SELECT Product_Category, SUM(total_price) AS total_revenue
FROM sales
GROUP BY Product_Category
ORDER BY total_revenue DESC;
"""

# Run query and load results into pandas DataFrame
result = pd.read_sql(query, conn)

print("Total sales revenue by product category:")
print(result)
