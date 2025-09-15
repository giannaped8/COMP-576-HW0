#Task 4:
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 1000)
y = np.cos(x)

plt.plot(x, y, color='pink')
plt.title('My Perfectly Pink Cosine Wave!')
plt.show()