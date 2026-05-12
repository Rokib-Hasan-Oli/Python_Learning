import csv
import matplotlib.pyplot as plt

file = open("student_scores.csv","r")
Filedata = csv.reader(file)
dataList = list(Filedata)
Math = []
Science = []
English = []
Student = []
i=0
for raw in dataList:
    if i>0:
        Math.append(int(raw[1]))
        Science.append(int(raw[2]))
        English.append(int(raw[3]))
        Student.append(raw[0])
    i+=1
    
M=0
S=0
E=0
for i in range(len(Student)):
    if Math[i]>Science[i] and Math[i]>English[i]:
        M+=1
    elif English[i]>Science[i] and English[i]>Math[i]:
        E+=1
    else:
        S+=1

Tsubject=["Math","Science","English"]
bestSub=[M,S,E]
z = [0.25,0.0,0.25]

plt.pie(bestSub, labels = Tsubject, explode=z,autopct="%0.3f%%")

plt.show()