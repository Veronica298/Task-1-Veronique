import pandas as pd

# Read Excel file
df = pd.read_excel("Dataset for Data Analytics.xlsx")

# Show first rows
print("FIRST 5 ROWS:")
print(df.head())

# Show missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Fill missing CouponCode values
df['CouponCode'] = df['CouponCode'].fillna('No Coupon')

# Check duplicates
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fix date format
df['Date'] = pd.to_datetime(df['Date'])

# Remove extra spaces
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

# Save cleaned dataset
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("\nDataset cleaned successfully!")