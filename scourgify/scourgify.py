import csv

new_fieldnames = ["first", "last", "house"]

with open("before.csv","r") as old_file, open("after.csv","w") as new_csv:
    rows_csv = csv.DictReader(old_file) # Reading old file
    writer = csv.DictWriter(new_csv, fieldnames=new_fieldnames) #Preparing for writing new file

    writer.writeheader() #Write field name in new csv file
    

    for row in rows_csv:

        house = row["house"]
        last_name = row["name"].split(",")[0]
        first_name = row["name"].split(",")[1].strip()

        dict_row = {"first": first_name, "last": last_name, "house":house}
        print(dict_row)