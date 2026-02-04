# Check string is Pallindrome or not 

n = input("Enter a string: ")
p=0                          #Pallindrome Checker
for i in (0,len(n)-1,1):
    if(n[i]==n[((len(n)-1)-i)]):
        p=1
    else:
        p=0
if(p==1):
    print("Pallindrome")
else:
    print("Not Pallindrome")