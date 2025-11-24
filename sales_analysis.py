# 1️⃣ 
# Import libraries
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# 2️⃣ Connect to MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sujalsingh26",   
    database="salesdb"        
)

mycursor = mydb.cursor()

# 3️⃣ Fetch data from table
mycursor.execute("SELECT product_name,category,region,month,sales FROM sales_table")
data = mycursor.fetchall()

# 4️⃣ Convert data to pandas DataFrame for analysis
df = pd.DataFrame(data, columns=['product_name', 'category', 'region','month','sales'])
print("Data fetched from database:")
print(df)

# Analysis

# 1️⃣ Product-wise total sales
product_sales = df.groupby('product_name')['sales'].sum().sort_values(ascending=False)
print("Total Sales per Product:")
print(product_sales)

# 2️⃣ Category-wise total sales
category_sales = df.groupby('category')['sales'].sum()
print("\nTotal Sales per Category:")
print(category_sales)

# 3️⃣ Region-wise total sales
region_sales = df.groupby('region')['sales'].sum()
print("\nTotal Sales per Region:")
print(region_sales)

# 4️⃣ Month-wise sales trend
monthly_sales = df.groupby('month')['sales'].sum()
print("\nMonthly Sales Trend:")
print(monthly_sales)

import matplotlib.pyplot as plt
# Category-wise Pie Chart
category_sales = df.groupby('category')['sales'].sum()
plt.figure(figsize=(6,6))
category_sales.plot(kind='pie', autopct='%1.1f%%', startangle=140,
                    colors=['gold', 'lightcoral', 'lightskyblue'])
plt.title("Sales Distribution by Category")
plt.ylabel("")  # Hide y-label
plt.show()



