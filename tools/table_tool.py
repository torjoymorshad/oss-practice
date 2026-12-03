import argparse

import pandas as pd
from rich.console import Console
from rich.table import Table


parser = argparse.ArgumentParser(
    description="Filter server data and save it to Excel."
)
parser.add_argument("csv_path", help="Path to the input CSV file")
args = parser.parse_args()

df = pd.read_csv(args.csv_path)

# Keep servers with CPU usage of 80 or higher.
result = df[df["cpu"] >= 80]

table = Table(title=f"Servers with CPU >= 80 ({len(result)} rows)")

for column in result.columns:
    table.add_column(column)

for row in result.itertuples(index=False):
    table.add_row(*[str(value) for value in row])

Console().print(table)

result.to_excel("result.xlsx", index=False)
print("Saved result.xlsx")
