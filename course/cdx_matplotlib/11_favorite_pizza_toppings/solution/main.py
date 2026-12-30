import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
  "topping": ["Cheese", "Mushroom", "Pineapple", "Olives", "Artichoke"],
  "orders": [40, 25, 20, 10, 5]
})

plt.pie(df["orders"], labels=df["topping"], autopct="%d%%", explode=[0.1, 0, 0, 0, 0])
plt.title("Favorite pizza toppings")
plt.show()
