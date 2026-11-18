import argparse
import pandas as pd
from rich.console import Console
from rich.table import Table

parser = argparse.ArgumentParser()
parser.add_argument("csv_path")
args = parser.parse_args()

df = pd.read_csv(args.csv_path)

# Select servers with CPU usage over 60%
result = df[df["cpu"] > 60]

table = Table(title="High CPU Usage Servers")

for column in result.columns:
    table.add_column(column)

for row in result.itertuples(index=False):
    table.add_row(*[str(value) for value in row])

Console().print(table)

result.to_excel("result.xlsx", index=False)

print(f"Total matching servers: {len(result)}")
print("Saved result.xlsx")