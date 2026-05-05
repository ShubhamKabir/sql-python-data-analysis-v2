import sqlite3
import pandas as pd

# -------- STEP 1: CONNECT DATABASE --------
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# -------- STEP 2: CREATE TABLE --------
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    customer_id INTEGER,
    product TEXT,
    amount INTEGER,
    date TEXT
)
""")

# -------- STEP 3: LOAD CSV --------
df = pd.read_csv("data.csv")

# -------- STEP 4: INSERT INTO DATABASE --------
df.to_sql("sales", conn, if_exists="replace", index=False)

# -------- STEP 5: TOTAL SALES PER CUSTOMER --------
query1 = """
SELECT customer_id, SUM(amount) as total_spent
FROM sales
GROUP BY customer_id
"""
result1 = pd.read_sql(query1, conn)

print("\n--- Total Sales per Customer ---")
print(result1)

# -------- STEP 6: PRODUCT SALES RANKING --------
query2 = """
SELECT product, SUM(amount) as total_sales
FROM sales
GROUP BY product
ORDER BY total_sales DESC
"""
result2 = pd.read_sql(query2, conn)

print("\n--- Product Sales Ranking ---")
print(result2)

# -------- STEP 7: TOTAL ORDERS PER CUSTOMER --------
query3 = """
SELECT customer_id, COUNT(*) as total_orders
FROM sales
GROUP BY customer_id
"""
result3 = pd.read_sql(query3, conn)

print("\n--- Total Orders per Customer ---")
print(result3)

# -------- STEP 8: TOP 2 CUSTOMERS --------
query4 = """
SELECT customer_id, SUM(amount) as total_spent
FROM sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 2
"""
top_customers = pd.read_sql(query4, conn)

print("\n--- Top 2 Customers ---")
print(top_customers)

# -------- STEP 9: MONTHLY SALES --------
query5 = """
SELECT substr(date, 1, 7) as month, SUM(amount) as total_sales
FROM sales
GROUP BY month
ORDER BY month
"""
monthly_sales = pd.read_sql(query5, conn)

print("\n--- Monthly Sales ---")
print(monthly_sales)

# -------- STEP 10: PYTHON ANALYSIS --------
avg_order = df["amount"].mean()
high_value_sales = df[df["amount"] > 20000]

print("\n--- ADVANCED INSIGHTS ---")
print(f"Average Order Value: {avg_order:.2f}")
print(f"High Value Transactions (>20000): {len(high_value_sales)}")

# -------- STEP 11: FINAL BUSINESS INSIGHTS --------
top_customer = result1.loc[result1['total_spent'].idxmax()]
top_product = result2.loc[result2['total_sales'].idxmax()]

print("\n--- FINAL BUSINESS INSIGHTS ---")
print(f"Top Customer ID: {top_customer['customer_id']} with total spend {top_customer['total_spent']}")
print(f"Best Selling Product: {top_product['product']} with revenue {top_product['total_sales']}")
print(f"Average Order Value: {avg_order:.2f}")
print(f"High Value Transactions (>20000): {len(high_value_sales)}")

# -------- CLOSE CONNECTION --------
conn.close()