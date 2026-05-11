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

plt.plot(Student,Math, label = "Math", color='red', marker='*', markerfacecolor='gold', markersize=20)
plt.plot(Student,Science, label = "Science",color='red', marker='*', markerfacecolor='red', markersize=20)
plt.plot(Student,English, label = "English",color='red', marker='*', markerfacecolor='blue', markersize=20)
plt.xlabel("Students")
plt.ylabel("Math, Science, English")
plt. title("Students Mark graph ")
plt.legend() 

plt.show()