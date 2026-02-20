# Separate each digit of a number and print it on the new line 

num= int(input("Enter Number: "))

while num>0:
    print(num%10)
    num = int(num/10)
