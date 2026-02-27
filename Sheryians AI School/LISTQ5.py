# Check if List is sorted or not.

List1 = [1,2,3,4,5,6,7,8,9,10]
# List1 = [1,2,6,17,8,2,7,4,3,9,11,13]

greatest =  0
for i in range(len(List1)):
    if List1[i] > greatest:
        greatest = List1[i]
        continue
    else:
        print("List is not sorted")
        break
else:
    print("List is sorted")