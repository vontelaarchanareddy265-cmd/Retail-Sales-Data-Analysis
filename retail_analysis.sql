SELECT COUNT(*) FROM sales_data;
SELECT * FROM retail_sales_db.sales_data
LIMIT 10;
SELECT SUM(Sales) AS Total_Sales
FROM retail_sales_db.sales_data;
SELECT SUM(Profit) AS Total_Profit
FROM retail_sales_db.sales_data;
SELECT COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM retail_sales_db.sales_data;
SELECT Category,
       SUM(Sales) AS Total_Sales
FROM retail_sales_db.sales_data
GROUP BY Category
ORDER BY Total_Sales DESC;
SELECT Region,
       SUM(Sales) AS Total_Sales
FROM retail_sales_db.sales_data
GROUP BY Region
ORDER BY Total_Sales DESC;
SELECT `Customer Name`,
       SUM(Sales) AS Total_Sales
FROM retail_sales_db.sales_data
GROUP BY `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 5;
SELECT `Product Name`,
       SUM(Sales) AS Total_Sales
FROM retail_sales_db.sales_data
GROUP BY `Product Name`
ORDER BY Total_Sales DESC
LIMIT 5;