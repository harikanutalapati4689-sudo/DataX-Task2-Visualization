import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns

df = pd.read_csv("/home/claude/superstore.csv")

# Fix date
df['Order_Date'] = df['Order_Date'].str.replace('2202','202').str.replace('2202','202')
df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')
df['Year'] = df['Order_Date'].dt.year.fillna(2022).astype(int)

colors = ['#2196F3', '#FF5722', '#4CAF50', '#FF9800']
sns.set_style("whitegrid")

# ── Chart 1: Sales by Category (Bar) ──────────────
fig, ax = plt.subplots(figsize=(8, 5))
cat_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
bars = ax.bar(cat_sales.index, cat_sales.values, color=['#2196F3','#FF5722','#4CAF50'], width=0.5)
for bar, val in zip(bars, cat_sales.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000,
            f'₹{val:,.0f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
ax.set_title('Total Sales by Category', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Category', fontsize=12)
ax.set_ylabel('Total Sales (₹)', fontsize=12)
ax.set_ylim(0, cat_sales.max() * 1.2)
plt.tight_layout()
plt.savefig('/home/claude/chart1_category_sales.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 1 done")

# ── Chart 2: Sales by Region (Pie) ────────────────
fig, ax = plt.subplots(figsize=(7, 7))
region_sales = df.groupby('Region')['Sales'].sum()
wedges, texts, autotexts = ax.pie(
    region_sales.values,
    labels=region_sales.index,
    autopct='%1.1f%%',
    colors=['#2196F3','#FF5722','#4CAF50','#FF9800'],
    startangle=90,
    pctdistance=0.75
)
for text in autotexts:
    text.set_fontsize(12)
    text.set_fontweight('bold')
ax.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('/home/claude/chart2_region_pie.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 2 done")

# ── Chart 3: Yearly Sales Trend (Line) ────────────
fig, ax = plt.subplots(figsize=(8, 5))
yearly = df.groupby('Year')['Sales'].sum()
ax.plot(yearly.index, yearly.values, marker='o', color='#2196F3',
        linewidth=2.5, markersize=10)
for x, y in zip(yearly.index, yearly.values):
    ax.text(x, y + 2000, f'₹{y:,.0f}', ha='center', fontsize=10, fontweight='bold')
ax.fill_between(yearly.index, yearly.values, alpha=0.1, color='#2196F3')
ax.set_title('Yearly Sales Trend', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Total Sales (₹)', fontsize=12)
ax.set_xticks(yearly.index)
plt.tight_layout()
plt.savefig('/home/claude/chart3_yearly_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 3 done")

# ── Chart 4: Top 5 States by Sales (Horizontal Bar) ──
fig, ax = plt.subplots(figsize=(8, 5))
state_sales = df.groupby('State')['Sales'].sum().sort_values(ascending=True).tail(5)
bars = ax.barh(state_sales.index, state_sales.values,
               color=['#90CAF9','#64B5F6','#42A5F5','#2196F3','#1565C0'])
for bar, val in zip(bars, state_sales.values):
    ax.text(val + 500, bar.get_y() + bar.get_height()/2,
            f'₹{val:,.0f}', va='center', fontsize=10, fontweight='bold')
ax.set_title('Top 5 States by Sales', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Total Sales (₹)', fontsize=12)
ax.set_xlim(0, state_sales.max() * 1.25)
plt.tight_layout()
plt.savefig('/home/claude/chart4_top_states.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 4 done")

# ── Chart 5: Profit by Segment (Bar) ──────────────
fig, ax = plt.subplots(figsize=(8, 5))
seg_profit = df.groupby('Segment')['Profit'].sum().sort_values(ascending=False)
bar_colors = ['#4CAF50' if v >= 0 else '#F44336' for v in seg_profit.values]
bars = ax.bar(seg_profit.index, seg_profit.values, color=bar_colors, width=0.5)
for bar, val in zip(bars, seg_profit.values):
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 500 if val >= 0 else bar.get_height() - 2000,
            f'₹{val:,.0f}', ha='center', fontsize=11, fontweight='bold')
ax.set_title('Total Profit by Customer Segment', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Segment', fontsize=12)
ax.set_ylabel('Total Profit (₹)', fontsize=12)
ax.axhline(y=0, color='black', linewidth=0.8)
plt.tight_layout()
plt.savefig('/home/claude/chart5_segment_profit.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 5 done")

print("\nAll 5 charts saved!")
