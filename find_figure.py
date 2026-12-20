"""Search the figure guide by method, chart type, or figure ID."""
import csv
import sys
from pathlib import Path

def main():
    terms = [term.casefold() for term in sys.argv[1:]]
    with Path(__file__).with_name("catalog.tsv").open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            text = " | ".join(row.values())
            if all(term in text.casefold() for term in terms):
                print(text)

if __name__ == "__main__":
    main()
