# Economic Data Analysis and Prediction System
## Effect of Inflation on Purchasing Power in Pakistan

### Project purpose
This beginner-friendly Python project studies annual inflation and the Consumer Price Index (CPI) in Pakistan. It explains how a higher overall price level reduces what a fixed amount of money can buy.

### Project features
1. Reads a CSV dataset using Python file handling.
2. Displays annual inflation and CPI values.
3. Calculates average and highest inflation.
4. Illustrates the change in purchasing power of Rs. 10,000 relative to the 2010 price level.
5. Produces a simple next-year inflation estimate using the average of the latest three annual inflation rates.
6. Creates two graphs using Matplotlib.

### Files
- `main.py` — main Python program.
- `pakistan_inflation_data.csv` — annual data from 2010 through 2025.
- `inflation_trend.png` — ready-made inflation graph.
- `cpi_trend.png` — ready-made CPI graph.

### Requirements
- Python 3.8 or later
- Matplotlib (only needed for graphs)

### How to run in VS Code
1. Extract this ZIP folder.
2. Open VS Code.
3. Select **File > Open Folder** and choose `Economic_Data_Analysis_Pakistan`.
4. Open the VS Code terminal: **Terminal > New Terminal**.
5. Create a virtual environment:
   - Windows: `py -m venv .venv`
6. Activate it:
   - PowerShell: `.venv\Scripts\Activate.ps1`
   - Command Prompt: `.venv\Scripts\activate.bat`
7. Install Matplotlib: `python -m pip install matplotlib`
8. Open `main.py` and press the Run button, or type:
   `python main.py`

If activation is blocked in PowerShell, use Command Prompt in VS Code and run `.venv\Scripts\activate.bat`.
The two graph PNG files are already included for viewing. The program can also recreate them through menu option 4; that option needs Matplotlib.

### Important interpretation
The CPI index is set to 100 in 2010. The purchasing-power calculation is:
`Rs. 10,000 × 100 ÷ CPI index`
It expresses the approximate 2010 purchasing-power equivalent of Rs. 10,000 at a later year's price level. It is an educational illustration, not a measure of any one household's actual spending.

The estimate uses the mean of the latest three observed annual inflation rates. It is deliberately simple so a beginner can explain it. It is not an official forecast and should not be treated as a reliable prediction of actual inflation.

### Data sources
- World Bank, World Development Indicators — inflation, consumer prices (annual %), Pakistan, indicator `FP.CPI.TOTL.ZG`: https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG?locations=PK
- World Bank, World Development Indicators — CPI (2010=100), Pakistan, indicator `FP.CPI.TOTL`: https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=PK

Dataset coverage: 2010–2025. Values are rounded to two decimal places. The latest World Bank annual observation available in the sources checked for this project is 2025.
