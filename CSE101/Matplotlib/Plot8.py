import matplotlib.pyplot as plt

ages = [2, 5, 7, 13, 18, 20, 21, 30, 32, 40, 40, 40, 43, 44, 45, 45, 50, 57, 60, 70, 77, 90]
z= ["red"]

plt.hist(ages, bins=10,color=z ,edgecolor="black")

plt.show()