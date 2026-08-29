import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
orders = pd.read_csv(
    "../data/olist_orders_dataset.csv"
)

# Dataset information
print("Dataset Shape:", orders.shape)

print("\nColumns:")
print(orders.columns)

print("\nMissing Values:")
print(orders.isnull().sum())

print("\nDuplicate Rows:")
print(orders.duplicated().sum())

# Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

# Delivery duration
orders["delivery_days"] = (
    orders["order_delivered_customer_date"]
    - orders["order_purchase_timestamp"]
).dt.days

# Summary
print("\nSummary Statistics:")
print(orders.describe())

# Visualization
plt.figure(figsize=(8, 5))

sns.countplot(
    data=orders,
    x="order_status"
)

plt.title("Order Status Distribution")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
