import numpy as np
import pandas as pd

# Load dataset
df = pd.read_csv("egypt_real_estate_listings.csv")

# Convert columns to numeric
columns = ["price", "bedrooms", "bathrooms", "size"]

for col in columns:
    df[col] = pd.to_numeric(
        df[col].replace(r'[^0-9.]', '', regex=True),
        errors='coerce'
    )
    # Replace missing values with median (based on analysis)
    df[col] = df[col].fillna(df[col].median())

print("Missing values handled using Median imputation.")

