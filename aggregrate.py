
# Reflection:
# 1. All of the charts are clear and easy to read. I think someone could definitely understand the data from the charts and state key findings
# The only way I think the charts could be a little more clear is if I put the key finding in the title of the charts.

# 2. 
# Chart 1: The south region generated $605,454.95 in revenue, which was 28.61% above the average revenue.
# Chart 2: December had the highest monthly revenue that was 26.48% above the average revenue.
# Chart 3: the median order revenue was $144.99, compared to the mean of $409.32. 

# 3. I feel the most difficult part of this lab was understnading the python code using different functions and analyzing the data.
# There is a lot to remember when it comes to using the different functions and methods in python. I think I need to practice more with the different functions and methods to get a better understanding of how they work.





import seaborn as sns



# Exercise 1
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('data/cleaned_sales.csv', parse_dates=["order_date"])

region_revenue=df.groupby('region')['revenue'].sum().reset_index()

region_revenue = region_revenue.sort_values(
by='revenue', ascending=False
)

print(region_revenue)


# Exercise 2
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby('month')['revenue'].sum().reset_index()

# Exercise 2: monthly revenue trend
# Business question: which month generates the highest revenue?

plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue['month'], monthly_revenue['revenue'], marker='o', linewidth=2, color='#60a5fa')
plt.title("Total Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")


average_monthly_revenue = monthly_revenue['revenue'].mean()
peak_month = monthly_revenue.loc[monthly_revenue['revenue'].idxmax()]
percentage_above_average = ((peak_month['revenue'] - average_monthly_revenue) / average_monthly_revenue) * 100
print(f"peak month: {int(peak_month['month'])}")
print(f"percentage above average: {percentage_above_average:.2f}%")


# December had the highest monthly revenue that was 26.48 percent above the average monthly revenue



# Exercise 3

# Exercise 3: order revenue distribution
# Business question: what is the distribution of order revenue?


plt.figure(figsize=(10, 6))
plt.hist(df['revenue'], bins=20, color='lightcoral', edgecolor='black')
plt.title("distribution of order revenue")
plt.xlabel("order revenue ($)")
plt.ylabel("frequency")
plt.tight_layout()
plt.savefig("charts/q3_revenue_distribution.png")

print(f"median order size: ${df['revenue'].median():,.2f}")
print(f"mean order size: ${df['revenue'].mean():,.2f}")

# The order revenue is skewed to the right since most orders have a low revenue. A business analyst shold use the median to better
# represent the typical order size since it is less affected by unusually high values.

# Exercise 4: average revenue by category

# Business question: What product categories generate the highest average revenue per order?
# The best chart to use to answer this question would be a bar chart because it is the easiest way to compare revenues across different products 

category_revenue = df.groupby('product_category')['revenue'].mean().reset_index()
category_revenue = category_revenue.sort_values(by='revenue', ascending=False)
plt.figure(figsize=(10, 9))
plt.bar(category_revenue['product_category'], category_revenue['revenue'], color='#60a5fa')
plt.title("average revenue per order by product category")
plt.xlabel("product category")
plt.ylabel("average revenue ($)")
plt.tight_layout()
plt.xticks(rotation=45)
plt.savefig("charts/q4_custom.png")

print(category_revenue)

# Exercise 5: Seaborn revenue by region
# Business question: which product category has the highest average revenue?

plt.figure(figsize=(10, 6))
sns.barplot(data=region_revenue, x='region', y='revenue', color='steelblue')
plt.title('revenue by region (Seaborn)')
plt.xlabel('region')
plt.ylabel('total revenue ($)')
plt.tight_layout()
plt.savefig("charts/q5_revenue_by_region_seaborn.png")

# Seaborn adds a polished style which makes the chart easier to read with less lines than matplotlib.

# Exercise 6
region_summary = df.groupby('region').agg(total_revenue=('revenue', 'sum'), order_count=('order_id', 'count')).reset_index()
region_summary['average_order_value'] = (region_summary['total_revenue'] / region_summary['order_count'])
print(region_summary)

# The south region has the most orders with 1,465 orders and the North regoin had the highest order value of $453.996

