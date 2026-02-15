# ===============================
# INTERACTIVE SALES DASHBOARD
# Corrected for Your Dataset
# ===============================

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# -------------------------------
# Setup
# -------------------------------

sns.set_style("whitegrid")
sns.set_palette("Set2")

if not os.path.exists("visualizations"):
    os.makedirs("visualizations")

# -------------------------------
# Load Dataset
# -------------------------------

df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

print("Dataset Loaded Successfully")
print(df.head())

# -------------------------------
# KPI Calculations
# -------------------------------

total_sales = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
total_orders = len(df)

print("\nKPI SUMMARY")
print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Total Orders:", total_orders)

# -------------------------------
# SEABORN VISUALIZATIONS
# -------------------------------

# 1️⃣ Sales by Product (Barplot)
plt.figure(figsize=(10, 6))
sns.barplot(x="Product", y="Total_Sales", data=df)
plt.title("Total Sales by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/barplot_sales_by_product.png")
plt.close()

# 2️⃣ Boxplot - Sales Distribution by Product
plt.figure(figsize=(10, 6))
sns.boxplot(x="Product", y="Total_Sales", data=df)
plt.title("Sales Distribution by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/boxplot_sales_distribution.png")
plt.close()

# 3️⃣ Violin Plot - Region Analysis
plt.figure(figsize=(10, 6))
sns.violinplot(x="Region", y="Total_Sales", data=df)
plt.title("Sales Distribution by Region")
plt.tight_layout()
plt.savefig("visualizations/violinplot_region_sales.png")
plt.close()

# 4️⃣ Correlation Heatmap
plt.figure(figsize=(8, 6))
corr = df[["Quantity", "Price", "Total_Sales"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/heatmap_correlation.png")
plt.close()

# 5️⃣ Line Plot - Sales Trend Over Time
plt.figure(figsize=(10, 6))
sns.lineplot(x="Date", y="Total_Sales", data=df)
plt.title("Sales Trend Over Time")
plt.tight_layout()
plt.savefig("visualizations/lineplot_sales_trend.png")
plt.close()

print("Seaborn visualizations saved successfully.")

# -------------------------------
# INTERACTIVE PLOTLY CHARTS
# -------------------------------

# Interactive Line Chart
fig_line = px.line(
    df,
    x="Date",
    y="Total_Sales",
    color="Product",
    title="Interactive Sales Trend"
)
fig_line.write_html("visualizations/interactive_sales_trend.html")

# Interactive Bar Chart
fig_bar = px.bar(
    df,
    x="Product",
    y="Total_Sales",
    color="Region",
    barmode="group",
    title="Interactive Sales by Product"
)
fig_bar.write_html("visualizations/interactive_bar_chart.html")

# Interactive Scatter Plot
fig_scatter = px.scatter(
    df,
    x="Quantity",
    y="Total_Sales",
    color="Product",
    size="Price",
    hover_data=df.columns,
    title="Sales vs Quantity"
)
fig_scatter.write_html("visualizations/interactive_scatter.html")

print("Interactive charts saved successfully.")

# -------------------------------
# FINAL DASHBOARD (Combined)
# -------------------------------

fig_dashboard = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        "Sales by Product",
        "Sales Trend",
        "Sales Distribution",
        "Correlation"
    )
)

# Bar Data
bar_data = df.groupby("Product")["Total_Sales"].sum().reset_index()
fig_dashboard.add_trace(
    go.Bar(x=bar_data["Product"], y=bar_data["Total_Sales"]),
    row=1, col=1
)

# Trend Data
trend_data = df.groupby("Date")["Total_Sales"].sum().reset_index()
fig_dashboard.add_trace(
    go.Scatter(x=trend_data["Date"], y=trend_data["Total_Sales"]),
    row=1, col=2
)

# Box Plot
for product in df["Product"].unique():
    fig_dashboard.add_trace(
        go.Box(
            y=df[df["Product"] == product]["Total_Sales"],
            name=str(product)
        ),
        row=2, col=1
    )

# Heatmap
fig_dashboard.add_trace(
    go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns
    ),
    row=2, col=2
)

fig_dashboard.update_layout(
    height=800,
    width=1000,
    title_text="Interactive Sales Dashboard"
)

fig_dashboard.write_html("visualizations/final_dashboard.html")

print("Dashboard created successfully.")
print("All files saved in 'visualizations/' folder.")
