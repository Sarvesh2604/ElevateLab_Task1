import pandas as pd

# Load dataset
df = pd.read_csv("marketing_campaign.csv", sep="\t")  # tab-separated

# Display basic info
print("Initial Shape:", df.shape)
print("Missing values:\n", df.isnull().sum())

# 1. Rename Columns: Lowercase, replace spaces with underscores
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 2. Convert 'dt_customer' to datetime format
df['dt_customer'] = pd.to_datetime(df['dt_customer'], errors='coerce')

# 3. Handle Missing Values
# Drop rows with too many nulls or handle specific columns
df.dropna(subset=['income'], inplace=True)  # income is a key variable

# 4. Remove duplicates
df.drop_duplicates(inplace=True)

# 5. Standardize text fields
df['education'] = df['education'].str.strip().str.capitalize()
df['marital_status'] = df['marital_status'].str.strip().str.capitalize()

# 6. Fix Data Types
df['income'] = df['income'].astype(int)
df['kidhome'] = df['kidhome'].astype(int)
df['teenhome'] = df['teenhome'].astype(int)

# 7. Optional: Add new feature (e.g., total kids at home)
df['total_children'] = df['kidhome'] + df['teenhome']

# 8. Save Cleaned Dataset
df.to_csv("cleaned_marketing_campaign.csv", index=False)
print("Cleaned dataset saved successfully.")
