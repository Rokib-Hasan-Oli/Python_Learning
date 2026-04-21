contacts = { "Fred": 7235591, "Mary": 3841212, "Bob": 3841212, "Sarah": 2213278 }
myContact = input("Enter the contact name: ")
myNumber = contacts.get(myContact, 411)
print("The phone number of " + myContact + " is " + str(myNumber))
