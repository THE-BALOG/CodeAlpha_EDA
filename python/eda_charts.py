# ============================================
# EDA Charts Script
# Project: Video Game Sales Analysis
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # prevents display errors when saving

# ── LOAD CLEANED DATA ──────────────────────
input_path = 'C:/Users/HP/Documents/CodeAlpha_EDA/data/cleaned/vgsales_cleaned.csv'
df = pd.read_csv(input_path)

# ── CHART 1: TOP 10 GAMES BY GLOBAL SALES ──
top10 = df.nlargest(10, 'Global_Sales')[
    ['Name', 'Global_Sales']].reset_index(drop=True)

plt.figure(figsize=(12, 6))
plt.barh(top10['Name'], top10['Global_Sales'],
         color='steelblue', edgecolor='white')
plt.xlabel('Global Sales (Millions)', fontsize=12)
plt.title('Top 10 Best-Selling Video Games of All Time',
          fontsize=14, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(
    'C:/Users/HP/Documents/CodeAlpha_EDA/docs/chart1_top10_games.png', dpi=150)
plt.close()
print("Chart 1 saved.")

# ── CHART 2: TOTAL SALES BY GENRE ──────────
genre_sales = df.groupby('Genre')['Global_Sales'].sum(
).sort_values(ascending=False).reset_index()

plt.figure(figsize=(12, 6))
plt.bar(genre_sales['Genre'], genre_sales['Global_Sales'],
        color='coral', edgecolor='white')
plt.xlabel('Genre', fontsize=12)
plt.ylabel('Total Global Sales (Millions)', fontsize=12)
plt.title('Total Global Sales by Genre', fontsize=14, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig(
    'C:/Users/HP/Documents/CodeAlpha_EDA/docs/chart2_sales_by_genre.png', dpi=150)
plt.close()
print("Chart 2 saved.")

# ── CHART 3: GLOBAL SALES TREND BY YEAR ────
year_sales = df.groupby('Year')['Global_Sales'].sum().reset_index()

plt.figure(figsize=(14, 6))
plt.plot(year_sales['Year'], year_sales['Global_Sales'],
         color='seagreen', linewidth=2.5, marker='o', markersize=4)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Total Global Sales (Millions)', fontsize=12)
plt.title('Global Video Game Sales Trend by Year (1980-2020)',
          fontsize=14, fontweight='bold')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(
    'C:/Users/HP/Documents/CodeAlpha_EDA/docs/chart3_sales_trend.png', dpi=150)
plt.close()
print("Chart 3 saved.")

print("\nAll 3 charts saved to docs folder.")
