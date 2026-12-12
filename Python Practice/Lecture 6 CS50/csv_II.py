import csv
with open("csv_practice_I.csv", "r") as file:
    reader = csv.reader(file)
    for name,age in reader:
        print(f"{name}, {age}")

## Eg: In DictReader, we can read csv file as dictionary
##     if name and column are defined in row 0 of csv file, then we can access the values using the column names as keys in the dictionary.
##     csv.writer() for writing into code into csv file 

