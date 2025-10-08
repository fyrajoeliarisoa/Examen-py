import matplotlib.pyplot as plt
import numpy as np


x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)


fig, axs = plt.subplots(1, 2, figsize=(10, 4))


axs[0].plot(x, y1, color='pink')
axs[0].set_title('sin(x)')
axs[0].set_xlabel('x')
axs[0].set_ylabel('y')
axs[0].grid(True)


axs[1].plot(x, y2, color='grey')
axs[1].set_title('cos(x)')
axs[1].set_xlabel('x')
axs[1].set_ylabel('y')
axs[1].grid(True)


plt.tight_layout()
plt.show()
