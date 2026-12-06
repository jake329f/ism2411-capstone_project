""" 
ISM2411 Capstone - Retail Analysis
Jake Froman
Date: 12/5/2026

Business Questions:
    1. Which region had the highest average orders during the year?
    2. Because the South region had the highest average quantity sold, was there a seasonal pattern?
    3. Which product category saw the highest revenue?
    
AI Disclosure:
One of the main things I used AI for was to fix an issue with importing pandas. When I would use the run button, I would receive an error saying that there is no module for pandas.
So I used AI to help me find a way to go around that. Now, I just put into the terminal "python3 capstone_project.py" and it runs the code without any issues. 
"""
import pandas as pd
import matplotlib.pyplot as plt


# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_retail.csv"   # my data file
df = pd.read_csv("data/capstone_retail.csv")   # your dataset's file name
print(df.shape) #this function is used to determine the data set based off how many rows/columns there are. 
print(df.head()) #this function is used to see the first 5 rows of data to give us a basis for our data. This allows for an idea
# of the rest of the data that there will be.
df.info() #This function is used to display all other info about my DataFrame such as the type of Data (str, float, etc.)
print(df.isnull().sum()) #This function is used to display the number of missing values in each column.
print(df.describe()) #This function is used to display summary statistics for the DataFrame.


# ── 2. CLEAN ──────────────────────────────────────────────────
# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Drop rows missing essential identifiers
# Reason: cannot attribute revenue without an order date
df = df.dropna(subset=["order_date"])

# Parse order_date — coerce bad dates to NaT
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Fix unit_price: strip "$" and ",", convert to float
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float)

# Exclude returns (negative unit_price)
# Reason: question focuses on forward sales; returns analyzed separately
df = df[df["unit_price"] >= 0]

# Remove impossible values that describe() reveals
# Reason: a quantity of 9999 is a placeholder someone typed, not a real order
df = df[df["quantity_sold"] != 9999]

# Fill missing quantity_sold with median (low %, aggregate impact minimal)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].median())

# Fix category typos: case and spaces first, then the misspellings
# that value_counts() shows
df["product_category"] = df["product_category"].str.strip().str.title()
df["product_category"] = df["product_category"].replace(
    {"Electronix": "Electronics", "Furnitu Re": "Furniture"}
)

# Remove duplicates
df = df.drop_duplicates()
print("Clean shape:", df.shape)

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
df["revenue"] = df["unit_price"] * df["quantity_sold"] # Calculate revenue
df["month"] = df["order_date"].dt.month # Extract month from order_date
df["quarter"] = df["order_date"].dt.quarter # Extract quarter from order_date

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):") # Print descriptive statistics for the clean data
print(df.describe()) # Print the descriptive statistics
print("\nRevenue by Region:") # Print the total revenue by region, sorted in descending order
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False)) # Print the total revenue by product category, sorted in descending order

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Which region had the highest average orders during the year?
region_avg_quantity = df.groupby("region")["quantity_sold"].mean() 
plt.bar(region_avg_quantity.index, region_avg_quantity.values)
plt.title("Average Quantity Sold by Region") #This sets the title of the chart
plt.xlabel("Region") #This labels the x-axis of the chart
plt.ylabel("Average Quantity Sold") #This labels the y-axis of the chart
plt.xticks(rotation=45)  #This rotates the x-axis labels so that they are easier to read
plt.tight_layout() #This moves the chart around so that it fits without any part of it being cut off.
plt.savefig("charts/average_quantity_by_region.png", dpi=150) #This saves the chart to my charts folder
plt.show() #This displays the chart
# After looking at the chart created, it is evident that the four regions were close in their average quantity sold, however, the South region still had the highest average quantity sold. 

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# Because the South region had the highest average quantity sold, was there a seasonal pattern?
south_data = df[df["region"] == "South"] # Filter data for the South region
monthly_avg_quantity = south_data.groupby("month")["quantity_sold"].mean() # Calculate average quantity sold by month for the South region
plt.plot(monthly_avg_quantity.index, monthly_avg_quantity.values, marker='o') #This creates a line plot of the average quantity sold by month for the South region, with markers at each data point.
plt.title("Average Quantity Sold in South Region by Month") #This sets the title of the chart
plt.xlabel("Month") #This labels the x-axis per month of the chart
plt.ylabel("Average Quantity Sold") #This labels the y-axis of the chart
plt.xticks(range(1, 13)) #This sets the amount of clicks on the x-axis to 12, one for each month of the year.
plt.tight_layout() #This moves the chart around so that it fits without any part of it being cut off.
plt.savefig("charts/monthly_average_quantity.png", dpi=150) #This saves the chart to my charts folder
plt.show() #This shows the chart
# After reviewing the chart, it is evident that there is in fact a seasonal patten. The spring and summer months saw a higher averga quantity sold than the fall and winter months.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Which product category saw the highest revenue?
category_revenue = df.groupby("product_category")["revenue"].sum() # Calculate total revenue by product category
plt.bar(category_revenue.index, category_revenue.values) # This creates a bar chart of the total revenue by product category.
plt.title("Total Revenue by Product Category") #This titles the chart
plt.xlabel("Product Category") #This labels the x-axis of the chart
plt.ylabel("Total Revenue") #This labels the y-axis of the chart
plt.xticks(rotation=45) #This rotates the x-axis labels so that they are easier to read
plt.tight_layout() #This moves the chart around so that it fits without any part of it being cut off.
plt.savefig("charts/revenue_by_category.png", dpi=150) #This saves the chart to my charts folder
plt.show() #This shows the chart
# The chart shows that the category with the highest revenue was Electronics with over $800,000 in revenue. The next highest was Furniture with not even $400,000 in revenue. 

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False) #This saves the new, cleaned up data to my data folder .
print("\nCapstone complete. Clean data saved to data/clean_data.csv") 

