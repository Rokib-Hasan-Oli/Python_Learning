# Find the greatest element and print its index too? 

List1 = [1,2,-6,17,8,-2,7,4,-3,-9,11]

greatest =index= 0
for i in range(len(List1)):
    if List1[i] > greatest:
        greatest = List1[i]
        index = i

print("The greatest element :" , greatest,"Its index :",index)