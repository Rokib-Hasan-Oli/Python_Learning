# Separate each digit of a number and print it on the new line print its reverse

num= int(input("Enter Number: "))
rev = 0 
while num > 0:
    rev = rev*10 + (num%10)
    num = int(num/10)
    
while rev>0:
    print(rev%10)
    rev = int(rev/10)