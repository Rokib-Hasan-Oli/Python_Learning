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

plt.plot(Student,Math, label = "Math")
plt.plot(Student,Science, label = "Science")
plt.plot(Student,English, label = "English")
plt.xlabel("Students")
plt.ylabel("Math, Science, English")
plt. title("Students Mark graph ")
plt.legend() 

plt.show()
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

plt.bar(Student,Math, label = "Math")
plt.bar(Student,Science, label = "Science")
plt.bar(Student,English, label = "English")
plt.xlabel("Students")
plt.ylabel("Math, Science, English")
plt. title(f"Students Mark graph (Math: {M} Science: {S} English: {E}) ")
plt.legend() 

plt.show()

file.close