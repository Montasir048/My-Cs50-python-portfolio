
import sys
import csv
d = []
try:

    if len(sys.argv) <3 :
        sys.exit("Too few command-line arguments")
    if len(sys.argv) >3:
        sys.exit("Too many command-line arguments")
    if not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")
    if not sys.argv[2].endswith(".csv"):
        sys.exit("Not a CSV file")
    with open(sys.argv[1]) as file1 :
        read = csv.DictReader(file1)
        for r in read :
            last,first = r["name"].split(", ")
            d.append({"first":first,"last":last,"house":r["house"]})
    with open(sys.argv[2],"w",newline="") as file1:
        write = csv.DictWriter(file1,fieldnames=["first","last", "house"])
        write.writeheader()
        write.writerows(d)


except FileNotFoundError:
    sys.exit("File does not exist")
