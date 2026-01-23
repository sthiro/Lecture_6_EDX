import sys
import csv
from tabulate import tabulate


def file_reader():
    if len(sys.argv) > 2:  # Only accepts
        sys.exit("Too many command-line arguments")
    elif len(sys.argv) == 1:
        sys.exit("Too few command-line arguments")

    file_name = sys.argv[1]
    if not file_name.endswith(".csv"): #If inputed file name isnt a csv file
        sys.exit("Not a CSV file")

    tabulater(file_name)

def tabulater(file_name):
    try:
        with open(file_name, "r") as file:

            reader = csv.reader(file)
            rows = []
            for row in reader:
                rows.append(row)

            print(tabulate(rows, tablefmt="grid", headers="firstrow")) #Tabulate the csv file

    except FileNotFoundError: #if there is no csv file
        sys.exit("File does not exist")

def main():
    file_reader()

main()