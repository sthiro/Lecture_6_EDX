import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments") 

    before_csv = sys.argv[1]
    after_csv = sys.argv[2]
    file_IO(before_csv, after_csv)


def file_IO(before_csv, after_csv):
    try: 
        new_fieldnames = ["first", "last", "house"]

        with open(before_csv,"r") as old_file, open(after_csv,"w") as new_csv:
            rows_csv = csv.DictReader(old_file) # Reading old file
            writer = csv.DictWriter(new_csv, fieldnames=new_fieldnames) # Preparing for writing new file
            writer.writeheader() # Write field name in new csv file

            for row in rows_csv:

                house = row["house"]
                last_name = row["name"].split(",")[0]
                first_name = row["name"].split(",")[1].strip()
                dict_row = {"first": first_name, "last": last_name, "house":house}
                writer.writerow(dict_row)

    except FileNotFoundError:
        sys.exit(f"Could not read {before_csv}")

main()
