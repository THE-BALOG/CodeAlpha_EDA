# 🎮 Video Game Sales Analysis — Exploratory Data Analysis

## Project Overview
This project performs an end-to-end Exploratory Data Analysis (EDA)
on a dataset of 16,291 video game records spanning 1980 to 2020.
The goal is to uncover meaningful patterns in global video game sales
across genres, publishers, platforms, and regions using Python,
SQL Server, and documented insights.

---

## Problem Statement
The video game industry generates billions in revenue annually, yet
most games fail to make a significant impact. This analysis answers
five core business questions to help understand what drives sales,
which publishers lead the market, and where the biggest opportunities
lie geographically.

---

## Dataset
- **Source:** Kaggle — Video Game Sales by Gregory Smith
- **Link:** https://www.kaggle.com/datasets/gregorut/videogamesales
- **Raw Records:** 16,598
- **Cleaned Records:** 16,291
- **Columns:** 11
- **Time Range:** 1980 — 2020
- **Note:** All sales figures are in millions of units sold

---

## Tools Used
| Tool | Purpose |
|---|---|
| Microsoft Excel | Initial data exploration and missing value identification |
| Python (pandas) | Data cleaning, type conversion, descriptive statistics |
| SQL Server (SSMS) | Data storage and analytical querying |
| GitHub | Version control and project documentation |

---

## Folder Structure
CodeAlpha_EDA/

├── data/

│   ├── raw/               ← Original untouched dataset

│   └── cleaned/           ← Cleaned dataset (16,291 rows)

├── python/

│   ├── data_cleaning.py   ← Cleaning script

│   └── eda_summary.py     ← Descriptive statistics script

├── sql/

│   └── analysis_queries.sql ← All 6 analytical queries

├── docs/

│   └── insights_summary.md  ← Business questions and findings

└── README.md

---

## Business Questions
1. What are the top 10 best-selling video games of all time?
2. Which genre generates the highest total global sales?
3. Which publishers dominate global sales and who are the weakest?
4. How has global video game sales trended year over year?
5. Which region contributes the most to global sales?

---

## Methodology
**Step 1 — Data Exploration**
Opened raw CSV in Excel. Identified 11 columns and 16,598 rows.
Found 271 missing values in Year column and 58 in Publisher column
using Excel's Find function.

**Step 2 — Data Cleaning**
Used Python and pandas to:
- Drop rows with missing Year values (271 rows removed)
- Drop rows with missing Publisher values (58 rows removed)
- Convert Year column from float to integer
- Export cleaned file with 16,291 rows

**Step 3 — Database Setup**
Created VideoGameSalesDB in SQL Server. Imported all 16,291
cleaned records into dbo.GameSales table with correct data types.

**Step 4 — SQL Analysis**
Wrote 6 analytical queries to answer all 5 business questions.
Each query was tested, verified, and saved with comments.

**Step 5 — Descriptive Statistics**
Used Python to generate statistical summary of the full dataset
including mean, min, max, unique value counts, and top categories.

---

## EDA Visualizations

### Chart 1 — Top 10 Best-Selling Games of All Time
![Top 10 Games](docs/chart1_top10_games.png)

> Wii Sports dominates with 82.74M in global sales. 
> All top 10 titles are published by Nintendo.

---

### Chart 2 — Total Global Sales by Genre
![Sales by Genre](docs/chart2_sales_by_genre.png)

> Action games lead in total sales volume across all years.
> Sports and Shooter genres follow closely behind.

---

### Chart 3 — Global Sales Trend by Year (1980–2020)
![Sales Trend](docs/chart3_sales_trend.png)

> Industry sales peaked in the late 2000s driven by Wii and DS hardware.
> A sharp decline follows as digital sales (not captured here) took over.

---

## SQL Query Highlights

**Top 10 Best-Selling Games:**
```sql
SELECT TOP 10
    Rank, Name, Platform, Year, Genre, Publisher,
    ROUND(Global_Sales, 2) AS Global_Sales
FROM dbo.GameSales
ORDER BY Global_Sales DESC;
```

**Genre by Total Global Sales:**
```sql
SELECT
    Genre,
    ROUND(SUM(Global_Sales), 2) AS Total_Global_Sales,
    COUNT(*) AS Total_Games
FROM dbo.GameSales
GROUP BY Genre
ORDER BY Total_Global_Sales DESC;
```

**Regional Sales Comparison:**
```sql
SELECT
    ROUND(SUM(NA_Sales), 2) AS Total_NA_Sales,
    ROUND(SUM(EU_Sales), 2) AS Total_EU_Sales,
    ROUND(SUM(JP_Sales), 2) AS Total_JP_Sales,
    ROUND(SUM(Other_Sales), 2) AS Total_Other_Sales
FROM dbo.GameSales;
```

---

## Key Insights

1. **Nintendo dominates everything.** All top 10 best-selling games
   of all time are Nintendo titles. Wii Sports leads with 82.74M
   in global sales.

2. **Quality beats quantity.** Nintendo generated 1,784.43M in sales
   from 696 games. Electronic Arts generated 1,093M from 1,339 games.
   Nearly double the games, but far less revenue.

3. **North America drives the industry.** NA sales total 4,327.65M —
   more than Europe (2,406.69M) and Japan (1,284.27M) combined.

4. **Most games barely sell.** The average game sells only 0.54M
   copies globally. A tiny number of blockbuster titles drive the
   majority of industry revenue.

5. **The publisher gap is extreme.** Top publishers generate billions.
   Bottom publishers released 1 game with 0.01M in sales. The
   difference is staggering.

6. **Action dominates production.** 3,251 Action games exist in the
   dataset — the most of any genre. But volume of production does
   not guarantee sales leadership.

---

## Descriptive Statistics Summary
| Metric | Value |
|---|---|
| Total Records (cleaned) | 16,291 |
| Platforms | 31 |
| Genres | 12 |
| Publishers | 576 |
| Years Covered | 39 (1980—2020) |
| Average Global Sales | 0.54M |
| Maximum Global Sales | 82.74M (Wii Sports) |
| Minimum Global Sales | 0.01M |

---

## Limitations
- Dataset only covers games up to 2020 and may miss recent titles
- Sales figures represent physical copies only — digital sales
  are not included, which significantly undercounts modern games
- Some niche publishers and regional titles may be absent

---

## What I Learned
- Data cleaning is not optional. 307 rows with missing values
  would have distorted every result if left in.
- Defining business questions before analysis keeps work focused
  and purposeful.
- SQL is the most efficient tool for answering structured questions
  on large datasets.
- The gap between industry leaders and small publishers in gaming
  is far larger than expected.

---

## Future Improvements
- Connect Python directly to SQL Server using pyodbc to automate
  the full pipeline from cleaning to querying
- Add Power BI dashboard for interactive visual exploration
- Incorporate digital sales data for a more complete picture
- Extend analysis to include post-2020 data

---

## Author
**Balogun David (TheRareEngineer)**
Mechanical Engineering Student | Data Science & AI/ML Enthusiast
- GitHub: [https://github.com/THE-BALOG/python-journey]
- LinkedIn: [https://www.linkedin.com/in/david-oladimeji-330289415?utm_source=share_via&utm_content=profile&utm_medium=member_android]