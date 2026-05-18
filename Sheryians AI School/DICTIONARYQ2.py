# Write a Python program to sum all the values in a dictionary?

Dictionary = {0:1,1:3,2:4,3:7,4:9,5:11,6:13,7:14,8:15,10:16,13:18,14:19,17:21,19:23,24:25,26:26,28:27}
sum = 0
for i in Dictionary:
    sum+=Dictionary[i]

print(sum)