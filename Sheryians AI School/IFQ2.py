#Q2. Accept the gender from the user as char and print the respective greeting message
#     Ex - Good Morning Sir (on the basis of gender)

gen = input ("Enter your gender (M for Male and F for Female): ")

if gen == "M" or gen =="m":
    print("Good Morning Sir")
elif gen == "F" or gen =="f":
    print("Good Morning Madam")
else:
    print("Wrong entey")