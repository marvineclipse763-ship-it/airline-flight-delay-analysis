import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load data (using 500,000 rows for a strong sample that still runs in ~3 seconds)
df = pd.read_csv('flights.csv', nrows=500000)

# Data Cleaning: Drop the empty 'Unnamed: 27' column and remove cancelled flights
df = df.drop(columns=['Unnamed: 27'], errors='ignore')
df = df[df['CANCELLED'] == 0]

# Standard Aviation Rule: A flight is officially "Delayed" if it is 15+ minutes late
df['IS_DELAYED'] = df['ARR_DELAY'] >= 15

# Map IATA airline codes to readable names
airline_names = {
    'AA': 'American Airlines', 'DL': 'Delta Air Lines', 'UA': 'United Airlines',
    'WN': 'Southwest Airlines', 'B6': 'JetBlue Airways', 'AS': 'Alaska Airlines',
    'NK': 'Spirit Airlines', 'F9': 'Frontier Airlines', 'EV': 'ExpressJet',
    'OO': 'SkyWest Airlines', 'YV': 'Mesa Airlines', 'MQ': 'Envoy Air',
    'OH': 'PSA Airlines', '9E': 'Endeavor Air', 'YX': 'Republic Airways',
    'HA': 'Hawaiian Airlines', 'VX': 'Virgin America'
}
df['AIRLINE_NAME'] = df['OP_CARRIER'].map(airline_names).fillna(df['OP_CARRIER'])

print("=== QUESTION 1: WHICH AIRLINES EXPERIENCE THE MOST DELAYS? ===")
airline_summary = df.groupby('AIRLINE_NAME').agg(
    Total_Flights=('ARR_DELAY', 'count'),
    Delay_Rate_Pct=('IS_DELAYED', lambda x: round(x.mean() * 100, 1)),
    Avg_Delay_Mins=('ARR_DELAY', lambda x: round(x.mean(), 1))
).sort_values(by='Delay_Rate_Pct', ascending=False)
print(airline_summary.head(10))

print("\n=== QUESTION 2: WHICH AIRPORTS HAVE THE HIGHEST DELAY RATES? ===")
# Filter for busy airports with at least 2,000 departures so small airports don't skew the list
airport_counts = df['ORIGIN'].value_counts()
busy_airports = airport_counts[airport_counts >= 2000].index
airport_summary = df[df['ORIGIN'].isin(busy_airports)].groupby('ORIGIN').agg(
    Departures=('DEP_DELAY', 'count'),
    Delay_Rate_Pct=('DEP_DELAY', lambda x: round((x >= 15).mean() * 100, 1)),
    Avg_Dep_Delay=('DEP_DELAY', lambda x: round(x.mean(), 1))
).sort_values(by='Delay_Rate_Pct', ascending=False)
print(airport_summary.head(10))

print("\n=== QUESTION 3: WHAT TIME OF DAY HAS THE MOST DELAYED FLIGHTS? ===")
# Extract the scheduled departure hour (e.g., 1517 -> 15, which is 3 PM)
df['DEP_HOUR'] = (df['CRS_DEP_TIME'] // 100).replace(24, 0)
hourly_delays = df.groupby('DEP_HOUR')['IS_DELAYED'].mean() * 100
print(hourly_delays.round(1))

print("\n=== QUESTION 4: WHAT ARE THE MAIN CAUSES OF FLIGHT DELAYS? ===")
delay_causes = {
    'Late Arriving Aircraft': df['LATE_AIRCRAFT_DELAY'].sum(),
    'Airline / Carrier Issue': df['CARRIER_DELAY'].sum(),
    'Air Traffic / NAS': df['NAS_DELAY'].sum(),
    'Extreme Weather': df['WEATHER_DELAY'].sum(),
    'Security': df['SECURITY_DELAY'].sum()
}
causes_series = pd.Series(delay_causes)
causes_pct = (causes_series / causes_series.sum() * 100).round(1)
print(causes_pct)

# --- GENERATE & SAVE CHARTS FOR YOUR PORTFOLIO ---
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Airline Flight Delay & Operations Analysis (2018 US DOT Data)', fontsize=16, fontweight='bold')

# Chart 1: Top 8 Airlines by Delay Rate
top_airlines = airline_summary.head(8)
sns.barplot(x=top_airlines['Delay_Rate_Pct'], y=top_airlines.index, ax=axes[0, 0], palette='Reds_r', hue=top_airlines.index, legend=False)
axes[0, 0].set_title('1. Top Airlines by Delay Rate (%)')
axes[0, 0].set_xlabel('Flights Delayed 15+ Mins (%)')
axes[0, 0].set_ylabel('')

# Chart 2: Top 8 Busy Airports by Departure Delay Rate
top_airports = airport_summary.head(8)
sns.barplot(x=top_airports.index, y=top_airports['Delay_Rate_Pct'], ax=axes[0, 1], palette='Blues_r', hue=top_airports.index, legend=False)
axes[0, 1].set_title('2. Top Busy Airports by Departure Delay Rate (%)')
axes[0, 1].set_xlabel('Origin Airport (IATA Code)')
axes[0, 1].set_ylabel('Delayed Departures (%)')

# Chart 3: Delay Rate by Time of Day
sns.lineplot(x=hourly_delays.index, y=hourly_delays.values, marker='o', color='darkorange', linewidth=2.5, ax=axes[1, 0])
axes[1, 0].set_title('3. Delay Rate by Scheduled Departure Hour (0–23)')
axes[1, 0].set_xlabel('Hour of Day (24-Hour Clock)')
axes[1, 0].set_ylabel('Flights Delayed (%)')
axes[1, 0].set_xticks(range(0, 24, 2))

# Chart 4: Share of Total Delay Minutes by Cause
sns.barplot(x=causes_pct.values, y=causes_pct.index, ax=axes[1, 1], palette='viridis', hue=causes_pct.index, legend=False)
axes[1, 1].set_title('4. Primary Causes of Delay (% of Total Delay Minutes)')
axes[1, 1].set_xlabel('Share of Delay Minutes (%)')
axes[1, 1].set_ylabel('')

plt.tight_layout()
plt.savefig('flight_delay_dashboard.png', dpi=300)
print("\nSaved visual dashboard as 'flight_delay_dashboard.png' in your folder!")
plt.show()
