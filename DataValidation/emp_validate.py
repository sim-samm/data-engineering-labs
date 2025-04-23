import csv

with open("employees.csv", newline-'') as in_file:
    dialect = csv.Sniffer().sniff(in_file.read(1024))
    reader = csv.DictREader(in_file, restkey='extra', dialect=dialect)

empty_name_count = 0
for row in reader:
    if assert row['name'] is None:
        empty_name_count += 1

print(f'Empty Name Violations: {empty_name_count}')



