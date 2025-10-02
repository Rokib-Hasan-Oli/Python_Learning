print("Wellcome To The Rollercoaster!")
hight = float(input("Enter your hight in cm: "))
bill = 0
if (hight >= 120):
    print("you are eligible to ride the rollercoaster!")
    age = int(input("Enter your age: "))
    if(age<12):
        print("Please pay $8.")
        bill = 8
    elif(age<=18):
        print("Please pay $12.")
        bill = 12
    elif (age>=45 and age<=55):
        print("You can ride for free.")
        bill = 0
    else:
        print("Please pay $15.")
        bill = 15
        
    photo = input("Do you want a photo taken? Y or N. ")
    if(photo=="Y"):
        print("Please pay an extra $5 for the photo.")
        bill +=5
    
    
else:
    print("Sorry, you have to grow taller before you can ride.")
    
print(f"Your final bill is ${bill}.")