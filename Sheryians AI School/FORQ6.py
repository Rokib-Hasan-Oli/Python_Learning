# Factorial of a number 

n = int(input("Enter Factorial Number : "))

if(n==0):
    Fac=0
    print ("Factorial Value :",Fac)
else:
    Fac=1
    for i in range(1,n+1):
        Fac*=i
    print ("Factorial Value :",Fac)