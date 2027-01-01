import argparse
import json

parser = argparse.ArgumentParser(description="Expense Tracker")

parser.add_argument('Expense', type=str, help="Expense Name",)
parser.add_argument("Amount", type=float, help="Money Expended")

args = parser.parse_args()

expense = {"Expense":args.Expense,"Amount": args.Amount}
print(expense)

try:
    with open("expense.json") as f:
        records = json.load(f)
except FileNotFoundError:
    records = []

records.append(expense)

with open("expense.json", "w") as f:
      json.dump(records, f)
    