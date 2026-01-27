# Write a Python program that accepts a sequence of comma-separated 
# numbers from the user and generates a list and a tuple of those numbers.
# Sample data : 3, 5, 7, 23
# Output :
# List : ['3', ' 5', ' 7', ' 23']
# Tuple : ('3', ' 5', ' 7', ' 23')

data = input("Sample data : ")
list = data.split(',')
T1=tuple(list)
print("List :",list)
print("Tuple :",T1)