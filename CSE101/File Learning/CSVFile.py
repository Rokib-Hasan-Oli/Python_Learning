import csv

file = open("students_sample.csv","r")
reader = csv.reader(file)
for raw in reader:
    print(raw)
file.close