import pandas as pd

# Exercise 1
print("\n--- Exercise 1 ---\n")

with open ("data/messy_sales.csv") as csv:
    df = pd.read_csv(csv)
    df.info()
    print(df.isnull().sum())
    # Write the 3 comments here



# Exercise 2
print("\n--- Exercise 2 ---\n")

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)



# Exercise 3
print("\n--- Exercise 3 ---\n")

print(f"Shape before drops: {df.shape}")

df = df.dropna(subset=["order_id", "order_date"])
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print(f"Shape after drops: {df.shape}")

print(df.isnull().sum())

# Exercise 4
print("\n--- Exercise 4 ---\n")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print(f"Bad dates: {df['order_date'].isnull().sum()}")

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise 5
print("\n--- Exercise 5 ---\n")

print(f"Duplicate rows before drop: {df.duplicated().sum()}")
df = df.drop_duplicates()
print(f"Shape after drops: {df.shape}")

# Exercise 6
print("\n--- Exercise 6 ---\n")