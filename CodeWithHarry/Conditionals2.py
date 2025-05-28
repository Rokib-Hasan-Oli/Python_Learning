Number1= int(input("Enter Number 1 : "))
Number2= int(input("Enter Number 2 : "))
Number3= int(input("Enter Number 3 : "))
Number4= int(input("Enter Number 4 : "))

if(Number1>Number2 and Number1>Number3 and Number1>Number4):
    print("Number 1 is the largest number",Number1)

elif(Number2>Number1 and Number2>Number3 and Number2>Number4):
    print("Number 2 is the largest number",Number2)

elif(Number3>Number1 and Number3>Number2 and Number3>Number4):
    print("Number 3 is the largest number",Number3)

else:
    print("Number 4 is the largest number",Number4)
    