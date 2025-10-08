import numpy as np
import matplotlib.pyplot as plt


a = np.linspace(0, 10, 11)
b = a ** 4

x = np.arange(0, 10)
y = 2 * x


fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 8))


axes[0][0].plot(a, b)
axes[0][0].set_title('Graphe en position (0,0)')

axes[0][1].plot(y, x)
axes[0][1].set_title('Graphe en position (0,1)')

axes[1][0].plot(b, a)
axes[1][0].set_title('Graphe en position (1,0)')

axes[1][1].plot(x, y)
axes[1][1].set_title('Graphe en position (1,1)')
axes[1][1].set_xlabel('x')
axes[1][1].set_ylabel('y')


fig.suptitle("Exemple de sous-graphes avec matplotlib", fontsize=16)


fig.subplots_adjust(wspace=0.9, hspace=0.3)


fig.savefig('mes_sous_graphes.png', bbox_inches='tight')


plt.show()
