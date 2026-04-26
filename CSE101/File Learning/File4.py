infile = open("input_marry.txt","r")
for line in infile:
    wordList = line.split()
    for word in wordList:
        print(word.strip("."))
infile.close()
