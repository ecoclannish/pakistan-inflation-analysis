# Project Report
## Economic Data Analysis and Prediction System
### Effect of Inflation on Purchasing Power in Pakistan

**Objective:** To analyze annual inflation and CPI trends in Pakistan and demonstrate how rising prices reduce the purchasing power of a fixed amount of money.

**Dataset:** Annual World Bank World Development Indicators data for Pakistan, 2010–2025. The dataset contains year, annual inflation rate, and CPI index (2010=100).

**Methodology:** The Python program reads the CSV file, stores each observation in a dictionary, collects records in a list, calculates summary statistics, converts CPI into a purchasing-power illustration, and estimates the next year's inflation using the mean of the latest three annual rates.

**Economic formula:** Purchasing power equivalent = Rs. 10,000 × 100 ÷ CPI index.

**Main finding:** The CPI index rises from 100 in 2010 to 400.52 in 2025. This means the consumer price index is about four times its 2010 level. The purchasing-power equivalent of a fixed Rs. 10,000 therefore falls as the CPI rises.

**Prediction:** The program's estimate is the average of the 2023, 2024, and 2025 inflation rates. It is a simple classroom estimate, not an official forecast.

**Conclusion:** Inflation matters because it reduces the amount of goods and services that a fixed amount of money can buy. Monitoring inflation and CPI helps people understand changes in the cost of living.

**Limitations:** Annual national averages do not reflect every household's spending pattern. A simple moving average cannot predict unexpected economic shocks.

**Sources:** World Bank World Development Indicators, indicators FP.CPI.TOTL.ZG and FP.CPI.TOTL, Pakistan.
