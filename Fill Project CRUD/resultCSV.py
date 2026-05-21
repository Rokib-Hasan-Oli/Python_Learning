import csv
def grade_policy(G):
        if G=="A":
               return 4.0
        elif G=="A-":
               return 3.7
        elif G=="B+":
               return 3.3
        elif G=="B":
               return 3.0
        elif G=="B-":
               return 2.7
        elif G=="C+":
               return 2.3
        elif G=="C":
               return 2.0
        elif G=="C-":
               return 1.7
        elif G=="D+":
               return 1.3
        elif G=="D":
               return 1.0
        elif G=="F":
               return 0.0

fileR= open("Result.csv","r")
data = csv.reader(fileR)
Title = True
for row in data:
       if Title == True:
              print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[6]} | {row[7]} | {row[8]} | {row[9]} | {row[10]} | Total.Cr")
              Title = False
       else:
              print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[6]} | {row[7]} | {row[8]} | {row[9]} | {row[10]} | Total.Cr")
              