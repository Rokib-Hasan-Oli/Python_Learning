#Q5. Accept a year and check if it a leap year or not (google to find out what is a leap year)
Year= int(input("Enter Year : "))
if (Year%400==0):
    print(f"This {Year} is a leap year.")
elif (Year%4==0 and Year%100!=0):
    print(f"This {Year} is a leap year.")
else:
    print(f"This {Year} is not a leap year.")