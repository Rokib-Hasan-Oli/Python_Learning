print("Wellcome To The Rollercoaster!")
hight = float(input("Enter your hight in cm: "))

if (hight >= 120):
    print("you are eligible to ride the rollercoaster!")
    age = int(input("Enter your age: "))
    if(age<12):
        print("Please pay $8.")
    elif(age<=18):
        print("Please pay $12.")
    else:
        print("Please pay $15.")
else:
    print("Sorry, you have to grow taller before you can ride.")