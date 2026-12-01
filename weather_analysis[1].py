import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("weather_data.csv")


def load_data():
    records = []
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            records.append({
                "year": int(row["year"]),
                "temperature": float(row["average_temperature"])
            })
    return records


def predict_next_year(records):
    x = [r["year"] for r in records]
    y = [r["temperature"] for r in records]
    x_mean = sum(x) / len(x)
    y_mean = sum(y) / len(y)
    denominator = sum((value - x_mean) ** 2 for value in x)

    if denominator == 0:
        return y_mean

    slope = sum((a - x_mean) * (b - y_mean) for a, b in zip(x, y)) / denominator
    intercept = y_mean - slope * x_mean
    return slope * (max(x) + 1) + intercept


def main():
    data = load_data()
    print("=" * 55)
    print("       WEATHER DATA ANALYSIS AND PREDICTION")
    print("=" * 55)
    print("\\nHistorical Temperature Data:")
    for item in data:
        print(f"Year: {item['year']} | Average Temperature: {item['temperature']:.1f} C")

    average = sum(r["temperature"] for r in data) / len(data)
    highest = max(data, key=lambda r: r["temperature"])
    lowest = min(data, key=lambda r: r["temperature"])

    print("\\n--- Weather Analysis ---")
    print(f"Overall average temperature: {average:.2f} C")
    print(f"Highest recorded year: {highest['year']} ({highest['temperature']:.1f} C)")
    print(f"Lowest recorded year: {lowest['year']} ({lowest['temperature']:.1f} C)")
    print("\\n--- Prediction ---")
    print(f"Estimated average temperature for {data[-1]['year'] + 1}: {predict_next_year(data):.2f} C")
    print("\\nNote: This is an educational estimate based on sample data, not an official forecast.")


if __name__ == "__main__":
    main()
