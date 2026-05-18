# Count the frequency of each elements

List = [1,2,1,6,4,3,1,7,8,2,7,4,5,7,8,6,3,9,1,9,8,1,3,1,3]
di={}

for i in List:
    if i in di:
        di[i]+=1
    else:
        di[i]=1
print(di)