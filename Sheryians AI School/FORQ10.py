# Check wether the number is prime or not 

n = int(input("Enter the number : "))
p=1                          #Prime Checker
for i in range(2,n):
    if(n%i==0):
        p=0
        print (p)

if(p==1):
    print(f"{n} is a Prime")
else:
    print(f"{n} is not a Prime")