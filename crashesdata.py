import numpy as np
import matplotlib.pyplot as plt

x = np.array(["d1", "d2", "d3", "d4", "d5"])
y = np.array([80, 100,62, 76, 92])

plt.xlabel("Deaths")
plt.ylabel("Year")
plt.plot(x,y)
plt.show()

plt.scatter(x,y)
plt.show()

mylabels = ["Bible","OOP", "Calculus", "English", "Gateway"]
plt.pie(y, labels=mylabels)
plt.show()