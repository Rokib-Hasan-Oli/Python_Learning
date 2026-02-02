#Q4. Accept name and age from the user. Check if the user is a valid voter or not.
#      Ex- “hello shery you are a valid voter”
Name= (input("Enter Your Name : "))
Age= int(input("Enter Your Age : "))
if (Age>=18):
    print(f"Hello {Name} you are a valid voter")
else:
    print(f"Hello {Name} you are not a valid voter")