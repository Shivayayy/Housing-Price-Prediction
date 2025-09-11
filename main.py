import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("egypt_real_estate_listings.csv")

#To understand the columns in data and their datatypes
print(df.info())
#Shows all the columns as an object, that is even numeric values are being treated as Strings

#We need to convert this to numeric form!
columns = ["price", "bedrooms", "bathrooms", "size"]

for col in columns:
    df[col] = pd.to_numeric(
        df[col].replace(r'[^0-9.]', '', regex=True),
        errors='coerce'
    )
    missing_count = df[col].isna().sum()
    missing_percent = (missing_count / len(df)) * 100
    
    print(f"Column: {col}")
    print(f"  Missing values: {missing_count}")
    print(f"  Missing percentage: {missing_percent:.2f}%\n")

#for the dataset we are using we are using, removing column is not accurate way to fill the values as we have low percentage of missing value
#Though we can remove these rows, shouldn't impact statistical power of the data, but can impact
#we can try filling it with median and test the accuracy and try filling it with mean and test the accuracy


for col in columns:
    plt.figure(figsize=(12, 5))
    
    # Histogram
    plt.subplot(1, 2, 1)
    plt.hist(df[col].dropna(), bins=50, edgecolor='black')
    plt.xlabel(col.capitalize())
    plt.ylabel("Frequency")
    plt.title(f"Distribution of {col.capitalize()}")
    
    # Boxplot
    plt.subplot(1, 2, 2)
    plt.boxplot(df[col].dropna(), vert=False)
    plt.xlabel(col.capitalize())
    plt.title(f"Boxplot of {col.capitalize()}")
    
    plt.tight_layout()
    plt.show()


# replacing with median


for col in columns:
    df[col].fillna(df[col].median(),inplace = True)
    missing_count = df[col].isna().sum()
    print(missing_count)








