# Reverse a string without using in build functions.

n = input("Enter a string: ")
for i in range(len(n)-1,-1,-1):
    print(n[i],end="")