value = [1,25,47,32,14,95,15,45]

print(value)
for i in range(int(len(value)/2)):
    temp=value[i]
    value[i]=value[len(value)-(i+1)]
    value[len(value)-(i+1)]=temp
    #print(value)
print(value)