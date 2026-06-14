# ============================================
# Data Cleaning Script
# Project: Video Game Sales Analysis
# Internship: CodeAlpha
# ============================================

# Import the pandas library so we can work with data
import pandas as pd

# ── STEP 1: LOAD THE RAW DATA ──────────────────
# Read the CSV file from our data/raw folder
df = pd.read_csv(
    'C:/Users/HP/Documents/CodeAlpha_VideoGameSalesAnalysis/data/raw/vgsales_raw.csv')

# Print the shape: how many rows and columns we have
print("Original shape:", df.shape)

# ── STEP 2: PREVIEW THE DATA ──────────────────
# Show the first 5 rows so we can confirm it loaded correctly
print("\nFirst 5 rows:")
print(df.head())

# ── STEP 3: CHECK MISSING VALUES ──────────────
# Count how many missing/NaN values exist in each column
print("\nMissing values per column:")
print(df.isnull().sum())

# ── STEP 4: DROP ROWS WITH MISSING YEAR ───────
# We cannot analyze sales trends without a valid year
# So we remove all rows where Year is missing
df = df.dropna(subset=['Year'])

# ── STEP 5: DROP ROWS WITH MISSING PUBLISHER ──
# Publisher is needed for our publisher analysis question
# So we remove rows where Publisher is missing
df = df.dropna(subset=['Publisher'])

# ── STEP 6: CONVERT YEAR TO INTEGER ───────────
# Year was stored as a decimal (e.g. 2006.0)
# We convert it to a whole number (e.g. 2006)
df['Year'] = df['Year'].astype(int)

# ── STEP 7: CONFIRM CLEANING RESULTS ──────────
# Print the new shape after removing bad rows
print("\nCleaned shape:", df.shape)

# Confirm there are zero missing values remaining
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# ── STEP 8: SAVE THE CLEANED FILE ─────────────
# Export the cleaned data to our data/cleaned folder
output_path = 'C:/Users/HP/Documents/CodeAlpha_VideoGameSalesAnalysis/data/cleaned/vgsales_cleaned.csv'

df.to_csv(output_path, index=False)

print("\nCleaned file saved successfully!")
