
import matplotlib.pyplot as plt
import numpy as np


a = np.linspace(0, 10, 11)
b = a ** 4


x = np.arange(0, 10)
y = 2 * x


fig, axes = plt.subplots()


axes.plot(x, y, 'r')
axes.set_xlabel('x')
axes.set_ylabel('y')
axes.set_title('Titre du Graphique Simple')


plt.show()



fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 8))


axes[0][0].plot(a, b)
axes[0][0].set_title('Graphique 0,0 (a, b)')


axes[0][1].plot(y, x)
axes[0][1].set_title('Graphique 0,1 (y, x)')


axes[1][0].plot(b, a)
axes[1][0].set_title('Graphique 1,0 (b, a)')


axes[1][1].plot(x, y)
axes[1][1].set_title('Graphique 1,1 (x, y)')
axes[1][1].set_xlabel('Label X pour 1,1')



plt.tight_layout()


fig.suptitle("Titre au Niveau de la Figure", fontsize=16)

fig.subplots_adjust(top=0.92) 

 
fig.savefig('subplots.png', bbox_inches='tight')


plt.show()

fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 8))


axes[0][0].plot(a, b)
axes[1][1].plot(x, y)
axes[0][1].plot(y, x)
axes[1][0].plot(b, a)


fig.subplots_adjust(wspace=0.9, hspace=0.3)


plt.show()