# ✈️ Airline Flight Delay & Operations Analysis

![Flight Delay Dashboard](flight_delay_dashboard.png)

## 📌 Project Overview
An exploratory data analysis (EDA) of **500,000+ real US Department of Transportation (DOT) commercial flight records** using **Python, Pandas, Matplotlib, and Seaborn**. The goal of this project is to uncover operational bottlenecks in commercial aviation—identifying which airlines, hub airports, and departure windows suffer the highest delay rates, and quantifying the root causes behind flight delays.

---

## 🎯 Key Questions Answered
1. **Which airlines experience the most delays?**
2. **Which busy hub airports have the highest departure delay rates?**
3. **What time of day sees the highest concentration of delayed flights?**
4. **What are the primary operational causes of flight delays?**

---

## 🛠️ Data Cleaning & Methodology
To ensure statistical accuracy and prevent skewed metrics, the raw dataset was cleaned using the following industry-aligned rules:
* **FAA 15-Minute Standard:** Flights were classified as officially delayed (`IS_DELAYED`) only when arrival delay was **15 minutes or more**, avoiding distortion from minor 1–2 minute schedule variances.
* **Cancelled Flight Filtering:** Removed cancelled flights (`CANCELLED == 0`) so missing arrival timestamps did not bias delay averages.
* **Minimum Volume Threshold:** Filtered airport rankings to high-traffic hubs with **2,000+ departures** so low-volume regional airfields would not skew delay percentages.
* **Carrier Normalization:** Mapped raw IATA airline codes (`UA`, `AA`, `B6`, `WN`, etc.) to full commercial airline names for executive readability.

---

## 📊 Key Findings & Operational Insights

* **Primary Delay Drivers (71%+ Internal/Cascading):**
  * **Late Arriving Aircraft (38.8%)** and **Airline/Carrier Issues (32.3%)** accounted for over **71% of total delay minutes**, far outweighing Air Traffic/NAS (21.3%) and Extreme Weather (7.5%).
* **The Evening Cascade Effect:**
  * Early-morning departures at **5:00 AM** had the lowest delay rate (**10.4%**), steadily climbing throughout the day to peak between **5:00 PM (23.1%)** and **6:00 PM (23.6%)** as morning turnaround delays propagated down aircraft schedules.
* **Airport & Carrier Bottlenecks:**
  * **Chicago Midway (`MDW`)** recorded the highest departure delay rate among busy hubs (**29.8%**), followed by **West Palm Beach (`PBI`, 27.6%)**, **Fort Lauderdale (`FLL`, 25.1%)**, and congested Northeast hubs (**`BOS` 24.4%**, **`EWR` 24.0%**, **`JFK` 23.6%**).
  * **JetBlue Airways (`30.0%`)** and **PSA Airlines (`25.0%`)** experienced the highest overall arrival delay rates in the sample.

---

## 💡 Business Recommendations
* **Schedule Buffer Optimization:** Increase aircraft turnaround buffers at congested hubs (`MDW`, `EWR`, `JFK`, `ORD`) during afternoon peak windows (3:00 PM – 7:00 PM) to absorb cascading late-aircraft delays.
* **Itinerary Risk Scoring (Travel Tech):** Flight booking engines can flag tight evening connections through high-delay hubs and recommend early-morning departures (5:00 AM – 8:00 AM) for higher on-time reliability.

---

## 🚀 How to Run This Project
1. Download the 2018 flight dataset (`2018.csv`) from [Kaggle - Airline Delay and Cancellation Data](https://kaggle.com) and rename it to `flights.csv` in the project directory.
2. Install required Python libraries:
   ```bash
   pip install pandas matplotlib seaborn
   ```
3. Run the analysis script:
   ```bash
   python analyze_delays.py
   ```
