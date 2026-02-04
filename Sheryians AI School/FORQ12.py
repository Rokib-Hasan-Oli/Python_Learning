# Check string is Pallindrome or not 

# n = input("Enter a string: ")
# p=1                          #Pallindrome Checker
# for i in (0,len(n)-1,1):
#     if(n[i]!=n[((len(n)-1)-i)]):
#         p=0
#         break
# 
# if(p==1):
#     print("Pallindrome")
# else:
#     print("Not Pallindrome")

n = input("Enter a string: ")
p=""
for i in range(len(n)-1,-1,-1):
    p = p + n[i]

if p == n:
    print("Pallindrome")
else:
    print("Not Pallindrome")