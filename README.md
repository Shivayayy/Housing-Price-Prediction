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

- The **mean** works well when the distribution is symmetric and bell-shaped.
- The **median** is more robust in the presence of skewness and outliers.

This ensured that the dataset remained intact without losing valuable records.

---

#### 📊 Histogram & Boxplot Analysis for Imputation

To guide the choice between **mean** and **median**, histograms and boxplots were used to study the distribution of key features:

- **Price**

  - Distribution is **heavily right-skewed**, not bell-shaped.
  - Extreme outliers pull the mean significantly upward.
  - ✅ **Median is the best choice** for imputation.

- **Bedrooms & Bathrooms**

  - Both are **slightly right-skewed**.
  - While mean could be used, **median is safer** since it handles skewness better.

- **Size**
  - Contains **one major outlier** on the right tail.
  - Using the mean would distort the typical value.
  - ✅ **Median is the safer choice** here as well.
