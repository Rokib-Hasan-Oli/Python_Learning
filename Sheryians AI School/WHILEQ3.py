# Accept a number and check if it is a pallindromic number (If number and its reverse are equal?)

num= int(input("Enter Number: "))
real= num
rev = 0 
while num > 0:
    rev = rev*10 + (num%10)
    num = int(num/10)
print(rev,real)  
if real == rev:
    print("Pallindromic Number")
else:
    print("Not Pallindromic Number")