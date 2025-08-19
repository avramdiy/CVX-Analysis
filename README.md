# TRG Week 37

## $CVX (Chevron)

- A global energy giant offering stability, strong cash flows, and a ~5% dividend yield, making it a value play with steady long-term growth potential.

- https://www.kaggle.com/borismarjanovic/datasets

### 1st Commit

- Loaded data for initial view

### 2nd Commit

- Cleaned data by dropping OpenInt column and splitting into three dataframe objects.

- df1 contains 1970 - 1990

- df2 contains 1991 - 2005

- df3 contains 2006 - 2017

### 3rd Commit

- Added a new route `/df1_summary` to display summary statistics and key insights for df1 (1970-1990).
- The summary includes:
  - Date range covered
  - Missing values per column
  - Descriptive statistics (mean, std, min, max, etc.)
  - Average closing price
  - Maximum trading volume
  - Correlation matrix for numerical columns

### 4th Commit

- Added a new route `/df2_summary` to display summary statistics and key insights for df2 (1991-2005).
- The summary includes:
  - Date range covered
  - Missing values per column
  - Descriptive statistics (mean, std, min, max, etc.)
  - Average closing price
  - Maximum trading volume
  - Correlation matrix for numerical columns

### 5th Commit