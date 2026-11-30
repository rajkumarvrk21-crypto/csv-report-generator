import argparse
import csv
from collections import defaultdict
from pathlib import Path

def create_report(input_file, output_file):
    totals = defaultdict(float)
    counts = defaultdict(int)
    with open(input_file, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        required = {"category", "amount"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError("CSV must contain 'category' and 'amount' columns.")
        for row in reader:
            category = row["category"].strip() or "Uncategorized"
            amount = float(row["amount"])
            totals[category] += amount
            counts[category] += 1
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["category", "transactions", "total_amount"])
        for category in sorted(totals):
            writer.writerow([category, counts[category], f"{totals[category]:.2f}"])
    print(f"Report saved to: {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a category summary from sales CSV.")
    parser.add_argument("input_csv")
    parser.add_argument("--output", default="summary_report.csv")
    args = parser.parse_args()
    create_report(args.input_csv, args.output)
