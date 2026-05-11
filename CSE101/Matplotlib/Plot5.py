import matplotlib.pyplot as plt

x=["A","B","C","D","E"]
y=[4,8,2,1,7]
z=['r','g','b','black','pink']

plt.barh(x,y,color=z)
plt.xlim(0,10)
plt.ylim(-1,6)

plt.show()
