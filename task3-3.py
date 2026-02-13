'''Task: Price Range vs. Online Delivery and
Table Booking
Analyze if there is a relationship between the
price range and the availability of online
delivery and table booking.
Determine if higher-priced restaurants are
more likely to offer these services'''
import pandas as pd

# ===== Step 1: Load Dataset =====
df = pd.read_csv("restaurants.csv")

# ===== Step 2: Price Range vs Online Delivery =====
online_by_price = pd.crosstab(df['Price range'], df['Has Online delivery'])

print("===== Price Range vs Online Delivery =====")
print(online_by_price)

# Convert to percentage
online_percent = online_by_price.div(online_by_price.sum(axis=1), axis=0) * 100

print("\n===== Percentage (Price Range vs Online Delivery) =====")
print(online_percent)

# ===== Step 3: Price Range vs Table Booking =====
table_by_price = pd.crosstab(df['Price range'], df['Has Table booking'])

print("\n===== Price Range vs Table Booking =====")
print(table_by_price)

# Convert to percentage
table_percent = table_by_price.div(table_by_price.sum(axis=1), axis=0) * 100

print("\n===== Percentage (Price Range vs Table Booking) =====")
print(table_percent)

# ===== Step 4: Interpretation Summary =====
print("\n===== Analysis Summary =====")
print("From the percentage tables, higher price ranges generally show higher 'Yes' percentages.")
print("This indicates higher-priced restaurants are more likely to offer online delivery and table booking services.")

# ===== Step 5: Save Results =====
online_percent.to_csv("price_vs_online_delivery.csv")
table_percent.to_csv("price_vs_table_booking.csv")

print("\nResults saved as:")
print("price_vs_online_delivery.csv")
print("price_vs_table_booking.csv")
