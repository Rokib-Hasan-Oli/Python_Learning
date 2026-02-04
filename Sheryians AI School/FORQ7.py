# Print the sum of all even & odd numbers in a range separately 

n = int(input("Enter range number : "))
SumOdd= 0
SumEven= 0
for i in range(1,n+1):
    if(i%2==0):
        SumEven+=i
    else:
        SumOdd+=i
        
print(f"Sum of all even numbers: {SumEven} & odd numbers: {SumOdd} in a range {n}")