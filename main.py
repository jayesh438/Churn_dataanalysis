import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Read individual worksheets
df_customer = pd.read_excel('customer_churn_data_raw.xlsx', sheet_name='db_customer')
df_subscription = pd.read_excel('customer_churn_data_raw.xlsx', sheet_name='db_subscription')
df_support = pd.read_excel('customer_churn_data_raw.xlsx', sheet_name='db_support')


#drop pincode,interest
df_customer.drop(['pincode','interests'],axis=1, inplace=True)
#change data type dob
df_customer['dob'] = pd.to_datetime(df_customer['dob'])
#data standardize - gender
df_customer['gender'] = df_customer['gender'].replace({'Men':'Male', 'Women':'Female'})

df_customer['country'] = df_customer['country'].fillna('India')

df_support.drop(['col_1','comment'],axis=1, inplace=True)
df_support['complaint_date'] = pd.to_datetime(df_support['complaint_date'])

df_support.drop_duplicates(subset=['customerid'], keep='first', inplace=True)










# 2. Merge them together on customerid
merged_df = df_customer.merge(df_subscription, on='customerid', how='left') \
                       .merge(df_support, on='customerid', how='left')

# 3. View the combined Dataframe
# print(merged_df.head(200))

print(merged_df.columns)

# -------------------- Visualizations --------------------
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Histogram of monthly charges
plt.figure(figsize=(8, 5))
sns.histplot(merged_df['monthly_charges'].dropna(), kde=True, color='steelblue')
plt.title('Distribution of Monthly Charges')
plt.xlabel('Monthly Charges')
plt.ylabel('Count')
plt.tight_layout()
plt.show()

# 2. Bar plot of plan type distribution
plt.figure(figsize=(6, 4))
sns.countplot(data=merged_df, x='plan_type', order=merged_df['plan_type'].value_counts().index,
              palette='viridis')
plt.title('Plan Type Distribution')
plt.xlabel('Plan Type')
plt.ylabel('Count')
plt.tight_layout()
plt.show()

# 3. Correlation heatmap of numeric columns
numeric_cols = merged_df.select_dtypes(include='number')
plt.figure(figsize=(10, 8))
corr = numeric_cols.corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Heatmap of Numeric Features')
plt.tight_layout()
plt.show()

# -------------------- Additional Visualizations --------------------

# 4. Scatter plot: Monthly Charges vs Churn Score by Plan Type
plt.figure(figsize=(8,5))
sns.scatterplot(data=merged_df, x='monthly_charges', y='churn_score', hue='plan_type', palette='deep')
plt.title('Monthly Charges vs Churn Score by Plan Type')
plt.xlabel('Monthly Charges')
plt.ylabel('Churn Score')
plt.legend(title='Plan Type')
plt.tight_layout()
plt.show()

# 5. Box plot: CLTV distribution per Plan Type
plt.figure(figsize=(8,5))
sns.boxplot(data=merged_df, x='plan_type', y='cltv', palette='Pastel1')
plt.title('CLTV Distribution by Plan Type')
plt.xlabel('Plan Type')
plt.ylabel('CLTV')
plt.tight_layout()
plt.show()

# 6. Count plot: Gender distribution
plt.figure(figsize=(6,4))
sns.countplot(data=merged_df, x='gender', palette='Set2')
plt.title('Gender Distribution')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.tight_layout()
plt.show()

# -------------------- Extra Visualizations --------------------

# 7. Violin plot: Monthly Charges distribution per Plan Type
plt.figure(figsize=(8,5))
sns.violinplot(data=merged_df, x='plan_type', y='monthly_charges', palette='pastel')
plt.title('Monthly Charges Distribution by Plan Type')
plt.xlabel('Plan Type')
plt.ylabel('Monthly Charges')
plt.tight_layout()
plt.show()

# 8. Pairplot of numeric features (excluding NaNs)
sns.pairplot(merged_df.select_dtypes(include='number').dropna())
plt.suptitle('Pairwise Relationships of Numeric Features', y=1.02)
plt.show()
