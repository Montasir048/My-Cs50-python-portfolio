import sys
from tabulate import tabulate
import csv
try:
    if len(sys.argv) <2 :
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) >2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")
    with open(sys.argv[1]) as file:
        x = csv.DictReader(file)
        print(tabulate(x,headers="keys",tablefmt="grid"))
except FileNotFoundError:
    sys.exit("File does not exist")
