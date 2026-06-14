

USE VideoGameSalesDB;
EXEC sp_rename 'dbo.vgsales_cleaned', 'GameSales';

select *
from [dbo].[GameSales]

-- ================================================
-- QUERY 1: Top 10 Best-Selling Games of All Time
-- Business Question: Q1
-- ================================================

USE VideoGameSalesDB;

SELECT TOP 10 [Rank],[Name],[Platform],[Year],[Genre],[Publisher],ROUND([Global_Sales], 2) AS Global_Sales
FROM dbo.GameSales
ORDER BY Global_Sales DESC;

-- ================================================
-- QUERY 2: Genre With Highest Total Global Sales
-- Business Question: Q2
-- ================================================

SELECT
    Genre,
    ROUND(SUM(Global_Sales), 2) AS Total_Global_Sales,
    COUNT(*) AS Total_Games
FROM [dbo].[GameSales]
GROUP BY Genre
ORDER BY Total_Global_Sales DESC;

-- ================================================
-- QUERY 3: Top 10 Publishers by Global Sales
-- Business Question: Q3
-- ================================================

SELECT TOP 10 [Publisher], ROUND(SUM([Global_Sales]), 2) AS Total_Global_Sales,COUNT(*) AS Total_Games
FROM [dbo].[GameSales]
GROUP BY [Publisher]
ORDER BY Total_Global_Sales DESC;

-- ================================================
-- QUERY 4: Global Sales Trend by Year
-- Business Question: Q4
-- ================================================

SELECT [Year],ROUND(SUM([Global_Sales]), 2) AS Total_Global_Sales,COUNT(*) AS Total_Games
FROM [dbo].[GameSales]
GROUP BY [Year]
ORDER BY [Year]

-- ================================================
-- QUERY 5: Regional Sales Comparison
-- Business Question: Q5
-- ================================================

SELECT 
    ROUND(SUM([NA_Sales]), 2) AS Total_NA_Sales,
    ROUND(SUM([EU_Sales]), 2) AS Total_EU_Sales,
    ROUND(SUM([JP_Sales]), 2) AS Total_JP_Sales,
    ROUND(SUM([Other_Sales]), 2) AS Total_Other_Sales
FROM [dbo].[GameSales]

-- ================================================
-- QUERY 6: Bottom 10 Publishers by Global Sales
-- Business Question: Q3 (continued)
-- ================================================


SELECT TOP 10 [Publisher], ROUND(SUM([Global_Sales]), 2) AS Total_Global_Sales,COUNT(*) AS Total_Games
FROM [dbo].[GameSales]
GROUP BY [Publisher]
ORDER BY Total_Global_Sales;
