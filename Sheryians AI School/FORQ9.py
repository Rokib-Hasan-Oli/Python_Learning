# Accept a number and check if it a perfect number or not.
# -> A number whose sum of factors is equal to the number itself 
# ->  Ex -  6 = 1, 2, 3 =  

n = int(input("Enter factors number : "))
Check=0
print(n,"=",end=' ')
for i in range(1,n):
    if(n%i==0):
        Check+=i
        print(i,end=' ')
if (Check==n):
    print("=",Check)
    print("Perfect number")
else:
    print("=",Check)
    print("Not a Perfect number")