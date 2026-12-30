import matplotlib.pyplot as plt
import numpy as np

games = np.array([1, 2, 3, 4, 5])
bulls = np.array([102, 105, 110, 108, 106])
lakers = np.array([108, 112, 109, 114, 113])

plt.plot(games, bulls, label="Bulls", color="#CE1141", linestyle="-")
plt.plot(games, lakers, label="Lakers", color="#FDB927", linestyle="--")
plt.title("Bulls against Lakers")
plt.xlabel("Game")
plt.ylabel("Points")
plt.legend()
plt.show()
