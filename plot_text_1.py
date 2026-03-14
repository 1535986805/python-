import matplotlib.pyplot as plt

fig, ax = plt.subplots()
x_values = range(1,5001)
y_values = [x**3 for x in x_values]

ax.scatter(x_values,y_values,c=y_values,cmap=plt.cm.Greens)
plt.savefig('text1.png')
plt.show()  