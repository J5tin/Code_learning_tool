import pandas as pd

data = {
  "name": ["Bart", "Lisa", "Homer", "Marge"],
  "age": [10, 8, 39, 36],
  "sign": ["Taurus", "Virgo", "Taurus", "Pisces"]
}
contacts = pd.DataFrame(data)

print(contacts)
