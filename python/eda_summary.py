import pandas as pd

# Load the cleaned data
df = pd.read_csv(
    'C:/Users/HP/Documents/CodeAlpha_EDA/data/cleaned/vgsales_cleaned.csv')

# Overall statistical summary of all numeric columns
print("=== DESCRIPTIVE STATISTICS ===")
print(df.describe())

# How many unique values in key columns
print("\n=== UNIQUE VALUES ===")
print("Platforms:", df['Platform'].nunique())
print("Genres:", df['Genre'].nunique())
print("Publishers:", df['Publisher'].nunique())
print("Years:", df['Year'].nunique())

# Most common genre
print("\n=== TOP 5 GENRES BY GAME COUNT ===")
print(df['Genre'].value_counts().head())

# Most common platform
print("\n=== TOP 5 PLATFORMS BY GAME COUNT ===")
print(df['Platform'].value_counts().head())
