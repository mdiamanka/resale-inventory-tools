"""Calcul rapide des marges nettes à partir d'un inventaire CSV."""
import csv

with open("data/inventory_sample.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    total_profit = 0.0
    for row in reader:
        buy = float(row["buy_price"])
        sell = float(row["sell_price"])
        fees = float(row["fees"])
        profit = sell - buy - fees
        total_profit += profit
        print(f"- {row['item']} ({row['platform']}) : marge nette {profit:.2f} €")
    print(f"\nMarge totale estimée : {total_profit:.2f} €")
