# Separate each digit of a number and print it on the new line front to last

num= int(input("Enter Number: "))
n = 1
mul = 0
while num>0:
    while n>0:
        n = num 
        if n>=0 and n<=9:
            print(n)
            num = num - n*(10**mul)
        else:
            mul= mul+1
        n = num // (10**mul)