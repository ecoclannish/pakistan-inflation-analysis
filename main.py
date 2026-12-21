"""
Economic Data Analysis and Prediction System
Topic: Effect of Inflation on Purchasing Power in Pakistan

Beginner-friendly project using:
variables, lists, dictionaries, loops, functions, operators,
CSV file handling, and simple prediction.

Data: World Bank World Development Indicators, annual data through 2025.
The prediction is a classroom demonstration, not an official forecast.
"""

import csv
import os

DATA_FILE = "pakistan_inflation_data.csv"
STARTING_MONEY = 10000  # Example household budget in Pakistani rupees


def load_data():
    """Read annual inflation and CPI data from the CSV file."""
    records = []
    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                record = {
                    "year": int(row["Year"]),
                    "inflation": float(row["Inflation_Rate_Percent"]),
                    "cpi": float(row["CPI_Index_2010_100"])
                }
                records.append(record)
    except FileNotFoundError:
        print("Dataset file not found. Keep the CSV file in the same folder.")
    except (ValueError, KeyError):
        print("The dataset has an unexpected format.")
    return records


def show_data(records):
    """Display the dataset in a readable form."""
    print("\nYEAR     INFLATION (%)     CPI INDEX")
    print("-------------------------------------")
    for item in records:
        print(f'{item["year"]:<8} {item["inflation"]:<16.2f} {item["cpi"]:.2f}')


def purchasing_power(cpi_value):
    """Calculate the value of Rs. 10,000 compared with the 2010 price level."""
    return STARTING_MONEY * 100 / cpi_value


def analyze_data(records):
    """Find average inflation, highest inflation, and purchasing-power change."""
    if not records:
        print("No data available for analysis.")
        return

    inflation_values = []
    for item in records:
        inflation_values.append(item["inflation"])

    average_inflation = sum(inflation_values) / len(inflation_values)
    highest_record = max(records, key=lambda item: item["inflation"])
    first = records[0]
    latest = records[-1]

    first_power = purchasing_power(first["cpi"])
    latest_power = purchasing_power(latest["cpi"])
    reduction = first_power - latest_power

    print("\n--- DATA ANALYSIS ---")
    print(f"Average annual inflation ({first['year']}-{latest['year']}): {average_inflation:.2f}%")
    print(f"Highest inflation: {highest_record['inflation']:.2f}% in {highest_record['year']}")
    print(f"CPI index in {first['year']}: {first['cpi']:.2f}")
    print(f"CPI index in {latest['year']}: {latest['cpi']:.2f}")
    print(f"Illustrative purchasing power of Rs. {STARTING_MONEY:,} in {first['year']}: Rs. {first_power:,.2f}")
    print(f"Same amount measured against {latest['year']} prices: Rs. {latest_power:,.2f}")
    print(f"Approximate reduction in real purchasing power: Rs. {reduction:,.2f}")


def predict_next_year(records):
    """Use the average of the latest three annual rates as a simple estimate."""
    if len(records) < 3:
        print("At least three years of data are needed for this estimate.")
        return

    latest_three = []
    for item in records[-3:]:
        latest_three.append(item["inflation"])

    estimated_rate = sum(latest_three) / len(latest_three)
    next_year = records[-1]["year"] + 1

    print("\n--- SIMPLE INFLATION ESTIMATE ---")
    print(f"Average inflation of the latest three years: {estimated_rate:.2f}%")
    print(f"Classroom estimate for {next_year}: {estimated_rate:.2f}%")
    print("Note: This is a simple moving-average estimate, not an official forecast.")
    print("Actual inflation can change due to food, energy, exchange rates, taxes,")
    print("government policy, supply conditions, and other economic factors.")


def make_graphs(records):
    """Create two charts. Install matplotlib if it is not already installed."""
    try:
        import matplotlib.pyplot as plt

        years = []
        rates = []
        cpi_values = []

        for item in records:
            years.append(item["year"])
            rates.append(item["inflation"])
            cpi_values.append(item["cpi"])

        plt.figure(figsize=(9, 5))
        plt.plot(years, rates, marker="o")
        plt.title("Pakistan: Annual Inflation Rate (2010-2025)")
        plt.xlabel("Year")
        plt.ylabel("Inflation rate (%)")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("inflation_trend.png")
        plt.show()

        plt.figure(figsize=(9, 5))
        plt.plot(years, cpi_values, marker="o")
        plt.title("Pakistan: Consumer Price Index (2010=100)")
        plt.xlabel("Year")
        plt.ylabel("CPI index")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("cpi_trend.png")
        plt.show()

        print("Graphs saved as inflation_trend.png and cpi_trend.png.")
    except ImportError:
        print("Matplotlib is not installed. Install it with: pip install matplotlib")


def main():
    records = load_data()

    if not records:
        return

    while True:
        print("\n==============================================")
        print(" ECONOMIC DATA ANALYSIS AND PREDICTION SYSTEM")
        print(" Pakistan: Inflation and Purchasing Power")
        print("==============================================")
        print("1. View dataset")
        print("2. Analyze inflation and purchasing power")
        print("3. Estimate next year's inflation")
        print("4. Create graphs")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            show_data(records)
        elif choice == "2":
            analyze_data(records)
        elif choice == "3":
            predict_next_year(records)
        elif choice == "4":
            make_graphs(records)
        elif choice == "5":
            print("Thank you for using the project.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
