import csv

data = []

with open("stock_prices.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        data.append({
            "date": row["date"],
            "price": float(row["price"])
        })

    for i in range(1, len(data)):
        prev_price = data[i - 1]["price"]
        curr_price = data[i]["price"]

        daily_return = (curr_price - prev_price) / prev_price
        data[i]["return"] = daily_return

    # First row has no previous day
    data[0]["return"] = None

    window = 5

    for i in range(len(data)):
        if i < window - 1:
            data[i]["ma_5"] = None
        else:
            prices = [data[j]["price"] for j in range(i - window + 1, i + 1)]
            data[i]["ma_5"] = sum(prices) / window

with open("output.csv", "w", newline="") as file:
    fieldnames = ["date", "price", "return", "ma_5"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    for row in data:
        writer.writerow(row)

print(f"Processed {len(data)} rows and saved to output.csv")