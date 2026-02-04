# Count all letters, digits, and special symbols from a given string
# ->    Given: str1 = "P@#yn26at^&i5ve"
# ->    Expected Outcome:
# ->    Total counts of chars, digits, and symbols
# ->    Chars = 8
# ->    Digits = 3
# ->    Symbol = 4

n = input("Enter a string: ")
Chars = 0
Digits = 0
Symbol = 0
for i in n:
    if i.isdigit():
        Digits+=1
    elif i.isalpha():
        Chars+=1
    else:
        Symbol+=1

print(f"Total counts of chars, digits, and symbols\nChars = {Chars}\nDigits = {Digits}\nSymbol = {Symbol}")
        