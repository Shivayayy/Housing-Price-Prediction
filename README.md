# 🏠 Egypt Real Estate Price Prediction using Linear Regression

This project demonstrates building a **Linear Regression model** to predict real estate prices in Egypt.  
It follows the machine learning pipeline: **Data Loading → Data Preprocessing → Model Training → Evaluation → Fine-Tuning → Deployment**.

---

## ⚙️ Machine Learning Pipeline

### 1. Data Loading

The dataset contains real estate listings from Egypt, with attributes such as price, number of bedrooms, number of bathrooms, property size, and other descriptive details.  
At the start, many of the numeric values were stored in text form, which required standardization before use.

---

### 2. Data Preprocessing

To ensure the dataset could be analyzed effectively, several steps were taken:

- Converted property attributes such as price, bedrooms, bathrooms, and size into proper numerical values.
- Checked for missing data across these columns.

**Missing Value Report:**

- Price → 2.71% missing
- Bedrooms → 2.37% missing
- Bathrooms → 0.73% missing
- Size → 0.39% missing

#### Why Imputation Instead of Removal?

Since the percentage of missing data was very small (all below 3%), removing those records would unnecessarily reduce the size of the dataset. Instead, we replaced missing values using **statistical imputation**:

- The **mean** was considered because it works well for data that follows a normal distribution.
- The **median** was also considered because it is more robust in the presence of outliers.  
  This approach preserved the integrity of the dataset while ensuring that valuable records were not discarded.

---
