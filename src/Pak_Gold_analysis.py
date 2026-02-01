# import pandas as pd
# import matplotlib.pyplot as plt

# # Load data
# df = pd.read_csv("Gold_Pak_Data.csv")

# # Clean column names
# df.columns = df.columns.str.strip()


# df["Date"] = pd.to_datetime(df["Date"], errors="coerce")


# cols = ["Price", "Open", "High", "Low"]

# for col in cols:
#     df[col] = df[col].astype(str).str.replace(",", "")
#     df[col] = pd.to_numeric(df[col], errors="coerce")

# # Drop broken rows
# df = df.dropna(subset=["Date", "Price", "Open", "High", "Low"])

# print("Rows after cleaning:", len(df))
# print(df.head())

# # =============================
# # 1. Price Trend
# # =============================
# plt.figure(figsize=(10,5))
# plt.plot(df["Date"], df["Price"])
# plt.title("Gold Price Trend")
# plt.xlabel("Date")
# plt.ylabel("Price")
# plt.tight_layout()
# plt.savefig("price_trend.png")
# plt.close()

# # =============================
# # 2. High vs Low
# # =============================
# plt.figure(figsize=(10,5))
# plt.plot(df["Date"], df["High"], label="High")
# plt.plot(df["Date"], df["Low"], label="Low")
# plt.legend()
# plt.title("High vs Low Price")
# plt.tight_layout()
# plt.savefig("high_low.png")
# plt.close()

# # =============================
# # 3. Open vs Close
# # =============================
# plt.figure(figsize=(10,5))
# plt.plot(df["Date"], df["Open"], label="Open")
# plt.plot(df["Date"], df["Price"], label="Close")
# plt.legend()
# plt.title("Open vs Close Price")
# plt.tight_layout()
# plt.savefig("open_close.png")
# plt.close()

# # =============================
# # 4. Histogram
# # =============================
# import numpy as np

# plt.figure(figsize=(9,5))

# # Histogram
# plt.hist(df["Price"], bins=10)

# # Average price line
# avg_price = df["Price"].mean()
# plt.axvline(avg_price, linestyle="--", linewidth=2)

# # Labels
# plt.title("Gold Price Range (Most Common Prices)")
# plt.xlabel("Gold Price (PKR)")
# plt.ylabel("Number of Days")

# # Text on graph
# plt.text(avg_price, plt.ylim()[1]*0.9, "Average Price", rotation=90)

# plt.tight_layout()
# plt.savefig("price_distribution_simple.png")
# plt.close()

# # =============================
# # 5. Scatter
# # =============================
# plt.figure(figsize=(8,5))
# plt.scatter(df["Open"], df["Price"])
# plt.title("Open vs Close Relationship")
# plt.tight_layout()
# plt.savefig("scatter_open_close.png")
# plt.close()

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for better visuals
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (14, 8)
plt.rcParams['font.size'] = 12

# Load and clean data
df = pd.read_csv("Gold_Pak_Data.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Fix date
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Fix numeric columns - CORRECTED: Remove commas properly
numeric_cols = ["Price", "Open", "High", "Low"]
for col in numeric_cols:
    # Check if values are already numbers or strings with commas
    if df[col].dtype == 'object':
        df[col] = df[col].astype(str).str.replace(",", "")
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Verify prices are in proper range (should be 700,000 to 1,300,000)
print(f"✅ Price range check:")
print(f"   Min price: {df['Price'].min():,.0f} PKR")
print(f"   Max price: {df['Price'].max():,.0f} PKR")

# Sort by date
df = df.sort_values("Date").reset_index(drop=True)

print(f"\n📊 Data Summary:")
print(f"   Records: {len(df)}")
print(f"   Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")

# =============================
# 1. PRICE TREND - Fixed with proper labels
# =============================
plt.figure(figsize=(16, 8))
plt.plot(df["Date"], df["Price"], label="Daily Price", linewidth=2, alpha=0.7, color="blue")

# Calculate 7-day moving average
df["Price_MA7"] = df["Price"].rolling(window=7).mean()
plt.plot(df["Date"], df["Price_MA7"], label="7-Day Moving Average", linewidth=3, color="red", linestyle="--")

plt.title("Gold Price in Pakistan - 2025 to Early 2026", fontsize=18, fontweight='bold')
plt.xlabel("Date", fontsize=14)
plt.ylabel("Price (PKR)", fontsize=14)

# Format y-axis with proper thousands separators
ax = plt.gca()
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:,.0f}'))

plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("gold_price_trend_proper.png", dpi=300, bbox_inches='tight')
plt.close()

print("✅ Graph 1: Price trend saved")

# =============================
# 2. MONTHLY AVERAGE PRICE - Fixed
# =============================
# Extract month-year for grouping
df["Month_Year"] = df["Date"].dt.strftime("%b %Y")

# Group by month and calculate average
monthly_avg = df.groupby(df["Date"].dt.to_period("M"))["Price"].mean().reset_index()
monthly_avg["Month_Label"] = monthly_avg["Date"].dt.strftime("%b %Y")
monthly_avg["Date"] = monthly_avg["Date"].astype(str)

plt.figure(figsize=(16, 8))
bars = plt.bar(monthly_avg["Month_Label"], monthly_avg["Price"], 
               color=['#FFD700', '#FFC125', '#FFB90F', '#FFA500', '#FF8C00', 
                      '#FF7F00', '#FF6A00', '#FF4500', '#FF3030', '#FF1493', 
                      '#FF00FF', '#8A2BE2'][:len(monthly_avg)],
               edgecolor='black', linewidth=1)

plt.title("Monthly Average Gold Price (PKR)", fontsize=18, fontweight='bold')
plt.xlabel("Month", fontsize=14)
plt.ylabel("Average Price (PKR)", fontsize=14)
plt.xticks(rotation=45, ha='right')

# Format y-axis properly
ax = plt.gca()
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:,.0f}'))

# Add value labels on bars in millions for readability
for bar in bars:
    height = bar.get_height()
    price_in_lakhs = height / 100000  # Convert to lakhs (100,000)
    plt.text(bar.get_x() + bar.get_width()/2., height + 10000,
             f'{price_in_lakhs:.1f} Lakh\n({height:,.0f})', 
             ha='center', va='bottom', fontsize=9, fontweight='bold')

plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig("monthly_avg_price_proper.png", dpi=300, bbox_inches='tight')
plt.close()

print("✅ Graph 2: Monthly averages saved")

# =============================
# 3. PRICE RANGE (HIGH vs LOW) - Easy to understand
# =============================
plt.figure(figsize=(16, 8))

# Calculate daily range
df["Daily_Range"] = df["High"] - df["Low"]
df["Range_Percent"] = (df["Daily_Range"] / df["Price"]) * 100

# Plot
plt.plot(df["Date"], df["High"], label="Daily High", linewidth=2, color="green")
plt.plot(df["Date"], df["Low"], label="Daily Low", linewidth=2, color="red")

# Fill between for visual clarity
plt.fill_between(df["Date"], df["Low"], df["High"], alpha=0.2, color="yellow")

plt.title("Daily Trading Range - High vs Low Prices", fontsize=18, fontweight='bold')
plt.xlabel("Date", fontsize=14)
plt.ylabel("Price (PKR)", fontsize=14)

# Format y-axis
ax = plt.gca()
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:,.0f}'))

plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("price_range_proper.png", dpi=300, bbox_inches='tight')
plt.close()

print("✅ Graph 3: Price range saved")

# =============================
# 4. SIMPLE BAR CHART - Easiest to understand
# =============================
# Take last 30 days for a cleaner view
recent_data = df.tail(30)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 12))

# Bar chart of recent prices
bars1 = ax1.bar(recent_data["Date"].dt.strftime("%d-%b"), recent_data["Price"], 
                color='gold', edgecolor='black')
ax1.set_title("Last 30 Days Gold Prices", fontsize=16, fontweight='bold')
ax1.set_ylabel("Price (PKR)", fontsize=14)
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:,.0f}'))
ax1.tick_params(axis='x', rotation=45)
ax1.grid(axis='y', alpha=0.3)

# Add value labels (in lakhs for readability)
for bar in bars1:
    height = bar.get_height()
    price_lakhs = height / 100000
    ax1.text(bar.get_x() + bar.get_width()/2., height + 5000,
            f'{price_lakhs:.1f}L', ha='center', va='bottom', fontsize=9)

# Price change trend
ax2.plot(recent_data["Date"].dt.strftime("%d-%b"), recent_data["Price"], 
         marker='o', linewidth=2, color='darkblue')
ax2.fill_between(recent_data["Date"].dt.strftime("%d-%b"), 
                 recent_data["Price"].min(), recent_data["Price"], 
                 alpha=0.3, color='lightblue')
ax2.set_title("Price Trend - Last 30 Days", fontsize=16, fontweight='bold')
ax2.set_ylabel("Price (PKR)", fontsize=14)
ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:,.0f}'))
ax2.tick_params(axis='x', rotation=45)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("simple_gold_chart.png", dpi=300, bbox_inches='tight')
plt.close()

print("✅ Graph 4: Simple chart saved")

# =============================
# 5. PRICE SUMMARY CARD
# =============================
fig, ax = plt.subplots(figsize=(12, 6))
ax.axis('off')  # Hide axes

# Calculate key metrics
current_price = df["Price"].iloc[-1]
start_price = df["Price"].iloc[0]
total_change = current_price - start_price
percent_change = (total_change / start_price) * 100
avg_price = df["Price"].mean()
volatility = df["Price"].std()

# Create a summary text
summary_text = f"""
GOLD PRICE ANALYSIS - PAKISTAN

📅 Period: {df['Date'].min().strftime('%d %b %Y')} to {df['Date'].max().strftime('%d %b %Y')}

💰 PRICE SUMMARY:
• Starting Price: {start_price:,.0f} PKR
• Current Price:  {current_price:,.0f} PKR
• Total Change:   {total_change:+,.0f} PKR ({percent_change:+.1f}%)
• Average Price:  {avg_price:,.0f} PKR
• Highest Price:  {df['High'].max():,.0f} PKR
• Lowest Price:   {df['Low'].min():,.0f} PKR

📊 VOLATILITY:
• Price Range:    {df['High'].max() - df['Low'].min():,.0f} PKR
• Std Deviation:  {volatility:,.0f} PKR
• Daily Avg Change: {df['Price'].diff().abs().mean():,.0f} PKR

📈 MARKET INSIGHT:
Gold prices in Pakistan showed {'an upward' if percent_change > 0 else 'a downward'} trend
with {'high' if volatility > 50000 else 'moderate'} volatility during this period.
"""

# Display text
ax.text(0.1, 0.95, summary_text, fontsize=12, family='monospace', 
        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

plt.title("Gold Market Summary - Pakistan", fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig("gold_summary_card.png", dpi=300, bbox_inches='tight')
plt.close()

print("✅ Graph 5: Summary card saved")

print("\n" + "="*50)
print("🎯 ALL GRAPHS GENERATED SUCCESSFULLY!")
print("="*50)
print("\n📊 Your graphs now show:")
print("   • Proper PKR values (e.g., 750,000 instead of 0.75)")
print("   • Clear labels everyone can understand")
print("   • Formatted axes with comma separators")
print("   • Easy-to-read price values")