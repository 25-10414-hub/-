import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates
import os

# Set Korean font for matplotlib (Windows default: Malgun Gothic)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# Load the data
df = pd.read_csv('gold_price_1year.csv')

# Convert date column to datetime
df['날짜(date)'] = pd.to_datetime(df['날짜(date)'])

# Sort by date ascending
df = df.sort_values('날짜(date)')

# Since there are multiple records per day, we can use the daily average for trends
df_daily = df.groupby(df['날짜(date)'].dt.date).mean(numeric_only=True).reset_index()
df_daily['날짜(date)'] = pd.to_datetime(df_daily['날짜(date)'])

# Add Year-Month column for boxplots
df['YearMonth'] = df['날짜(date)'].dt.to_period('M').astype(str)

# Chart 1: Overall Trend of Gold Prices (Buying and Selling)
plt.figure(figsize=(12, 6))
plt.plot(df_daily['날짜(date)'], df_daily['살때 순금(s_pure)'], label='살 때 (순금)', color='#e74c3c', linewidth=2)
plt.plot(df_daily['날짜(date)'], df_daily['팔때 순금(p_pure)'], label='팔 때 (순금)', color='#3498db', linewidth=2)
plt.title('최근 1년 금 시세 트렌드 (순금 기준)', fontsize=16, fontweight='bold')
plt.xlabel('날짜', fontsize=12)
plt.ylabel('가격 (원)', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:,}".format(int(x))))
plt.tight_layout()
plt.savefig('gold_price_trend.png', dpi=300)
plt.close()

# Chart 2: Monthly Price Distribution (Boxplot for Buying Price)
plt.figure(figsize=(14, 7))
sns.boxplot(x='YearMonth', y='살때 순금(s_pure)', data=df, palette='viridis')
plt.title('월별 살 때 금 시세 분포 (순금)', fontsize=16, fontweight='bold')
plt.xlabel('연-월', fontsize=12)
plt.ylabel('가격 (원)', fontsize=12)
plt.xticks(rotation=45)
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:,}".format(int(x))))
plt.grid(True, axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('gold_price_distribution.png', dpi=300)
plt.close()

# Chart 3: Moving Averages (Buying Price)
df_daily['MA_7'] = df_daily['살때 순금(s_pure)'].rolling(window=7).mean()
df_daily['MA_30'] = df_daily['살때 순금(s_pure)'].rolling(window=30).mean()

plt.figure(figsize=(12, 6))
plt.plot(df_daily['날짜(date)'], df_daily['살때 순금(s_pure)'], label='살 때 (순금)', color='lightgray', alpha=0.8)
plt.plot(df_daily['날짜(date)'], df_daily['MA_7'], label='7일 이동평균', color='#f39c12', linewidth=2)
plt.plot(df_daily['날짜(date)'], df_daily['MA_30'], label='30일 이동평균', color='#8e44ad', linewidth=2.5)
plt.title('살 때 금 시세 및 이동평균선 (7일, 30일)', fontsize=16, fontweight='bold')
plt.xlabel('날짜', fontsize=12)
plt.ylabel('가격 (원)', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:,}".format(int(x))))
plt.tight_layout()
plt.savefig('gold_price_moving_avg.png', dpi=300)
plt.close()

print("Visualization images have been generated successfully.")
