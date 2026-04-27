inputFile = open("input.txt","r")
char = inputFile.read(1)
while char !="":
   print(char)
   char = inputFile.read(1)

inputFile.close()
print("---------------------------")
inputFile = open("input.txt","r")
char = inputFile.read(2)
while char !="":
   print(char)
   char = inputFile.read(3)

inputFile.close()