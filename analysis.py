import pandas as pd
import matplotlib.pyplot as plt


# STEP 1: Load Dataset


df = pd.read_csv("india_2000_2024_daily_weather.csv")

print("Columns in dataset:")
print(df.columns)


# STEP 2: Date Conversion


df['date'] = pd.to_datetime(df['date'])

df['Month'] = df['date'].dt.month
df['Year'] = df['date'].dt.year


# STEP 3: Create Average Temperature


df['avg_temp'] = (df['temperature_2m_max'] + df['temperature_2m_min']) / 2


# STEP 4: Monthly Temperature Trend


monthly_temp = df.groupby('Month')['avg_temp'].mean()

plt.figure()
plt.plot(monthly_temp.index, monthly_temp.values)
plt.xlabel("Month")
plt.ylabel("Average Temperature (°C)")
plt.title("Monthly Average Temperature Trend")
plt.show()


# STEP 5: Monthly Rainfall Trend


monthly_rain = df.groupby('Month')['precipitation_sum'].sum()

plt.figure()
plt.plot(monthly_rain.index, monthly_rain.values)
plt.xlabel("Month")
plt.ylabel("Total Rainfall")
plt.title("Monthly Rainfall Trend")
plt.show()


# STEP 6: Yearly Temperature Variation


yearly_temp = df.groupby('Year')['avg_temp'].mean()

plt.figure()
plt.plot(yearly_temp.index, yearly_temp.values)
plt.xlabel("Year")
plt.ylabel("Average Temperature (°C)")
plt.title("Yearly Temperature Variation")
plt.show()


# STEP 7: Yearly Rainfall Variation


yearly_rain = df.groupby('Year')['precipitation_sum'].sum()

plt.figure()
plt.plot(yearly_rain.index, yearly_rain.values)
plt.xlabel("Year")
plt.ylabel("Total Rainfall")
plt.title("Yearly Rainfall Variation")
plt.show()


# STEP 8: Probability of Rainy Day


rainy_days = df[df['precipitation_sum'] > 0].shape[0]
total_days = df.shape[0]

prob_rain = rainy_days / total_days

print("Probability of Rainy Day:", prob_rain)
