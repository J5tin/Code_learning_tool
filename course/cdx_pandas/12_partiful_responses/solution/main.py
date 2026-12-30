import pandas as pd

responses = pd.DataFrame({
  "name": ["Mei", "Arjun", "Lena", "Sam", "Aya", "Jo"],
  "answer": ["Yes", " yes ", "NO", "y", "Maybe", "n"]
})

responses["answer"] = responses["answer"].str.strip().str.lower().replace({"y": "yes", "n": "no"})
coming = (responses["answer"] == "yes").sum()

print(coming)
