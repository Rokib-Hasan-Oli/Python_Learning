#Q1. Accept two numbers and print the greatest between them.
Num1= float(input("Enter 1st Number : "))
Num2= float(input("Enter 2nd Number : "))
if (Num1>Num2):
    print(f"Greatest numbers between them is : {Num1}")
elif(Num1<Num2):
    print(f"Greatest numbers between them is : {Num2}")
else:
    print("Both are same ")