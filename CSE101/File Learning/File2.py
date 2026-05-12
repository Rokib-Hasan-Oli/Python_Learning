inputfile = open("Input.txt","r")
for line in inputfile:
    print(line.strip())
    print(line.split())
inputfile.close