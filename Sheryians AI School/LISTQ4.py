# Find the second greatest element?

List1 = [1,2,-6,17,8,-2,7,4,-3,-9,11,13]

greatest = Sgreatest = 0
for i in range(len(List1)):
    if List1[i] > greatest:
        Sgreatest = greatest
        greatest = List1[i]
    elif greatest > List1[i] and List1[i] > Sgreatest:
        Sgreatest = List1[i]

print("The greatest element :" , greatest,"The second greatest element :", Sgreatest )