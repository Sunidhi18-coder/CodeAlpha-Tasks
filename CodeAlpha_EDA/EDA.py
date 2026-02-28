...# --------------------------------------------
# 1. Import Libraries
# --------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --------------------------------------------
# Create folder for plots (if not exists)
# --------------------------------------------
os.makedirs("plots", exist_ok=True)

# --------------------------------------------
# Style for charts
# --------------------------------------------
sns.set(style="whitegrid", palette="muted")
plt.rcParams['figure.figsize'] = (8,5)
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

# --------------------------------------------
# 2. Load Dataset
# --------------------------------------------
df = pd.read_csv("eda_dataset.csv")

# Ensure numeric columns are numeric (avoids seaborn errors)
for col in ["Price", "Sales", "Rating", "Year"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# --------------------------------------------
# 3. EDA Questions 
# --------------------------------------------
questions = [
    "1. How many rows and columns are in the dataset?",
    "2. Are there any missing values in the dataset?",
    "3. What is the distribution of numerical columns?",
    "4. Are there any outliers?",
    "5. What is the relationship between Sales, Price, and Rating?",
    "6. How do different categories compare with each other?",
]

print("\n=== Important EDA Questions ===")
for q in questions:
    print(q)

# --------------------------------------------
# 4. Dataset Info
# --------------------------------------------
print("\n=== First 5 Rows ===")
print(df.head())

print("\n=== Dataset Info ===")
print(df.info())

print("\n=== Summary Statistics ===")
print(df.describe())

print("\n=== Missing Values ===")
print(df.isnull().sum())

print("\n=== Duplicate Rows ===")
print(df.duplicated().sum())

# --------------------------------------------
# 5. Visualizations
# --------------------------------------------

#Histogram: Price
plt.figure()
sns.histplot(df['Price'].dropna(), kde=True, color="teal", bins=10)
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")
plt.savefig("plots/price_distribution.png")
plt.close()

#Histogram: Sales
plt.figure()
sns.histplot(df['Sales'].dropna(), kde=True, color="orange", bins=10)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Count")
plt.savefig("plots/sales_distribution.png")
plt.close()

#Boxplot: Price & Sales
plt.figure()
sns.boxplot(data=df[['Price','Sales']], palette="pastel")
plt.title("Boxplot: Price and Sales")
plt.savefig("plots/price_sales_boxplot.png")
plt.close()

#Bar Chart: Average Sales by Category
if "Category" in df.columns:
    plt.figure()
    sns.barplot(x='Category', y='Sales', data=df, palette="viridis", ci=None)
    plt.title("Average Sales per Category")
    plt.xlabel("Category")
    plt.ylabel("Average Sales")
    plt.savefig("plots/avg_sales_by_category.png")
    plt.close()

#Scatter: Price vs Sales + Rating bubble
plt.figure()
sns.scatterplot(x='Price', y='Sales', size='Rating', data=df,
                hue=('Category' if 'Category' in df.columns else None),
                sizes=(50,200), alpha=0.7)
plt.title("Price vs Sales (Rating as bubble size)")
plt.xlabel("Price")
plt.ylabel("Sales")
plt.legend(bbox_to_anchor=(1.05,1), loc=2)
plt.savefig("plots/price_vs_sales_scatter.png")
plt.close()

#Correlation Heatmap
plt.figure(figsize=(7,5))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", linewidths=0.5)
plt.title("Correlation Heatmap")
plt.savefig("plots/correlation_heatmap.png")
plt.close()

#Sales Trend Over Year
if 'Year' in df.columns:
    sales_year = df.groupby('Year')['Sales'].sum().reset_index()
    plt.figure()
    sns.lineplot(x='Year', y='Sales', data=sales_year, marker="o", color="purple")
    plt.title("Total Sales Over Years")
    plt.xlabel("Year")
    plt.ylabel("Total Sales")
    plt.grid(True)
    plt.savefig("plots/sales_trend_over_years.png")
    plt.close()

print("\n=== EDA Completed")