import pandas as pd

guests = pd.DataFrame({
  "name": ["Mei", "Arjun", "Mei", "Lena", "Sam", "Aya"],
  "email": ["mei@x.com", None, "mei@x.com", "lena@x.com", None, None],
  "city": ["Singapore", "singapore", "Singapore", "Berlin", "SINGAPORE", "Berlin"]
})

missing_emails = guests["email"].isna().sum()
copies = guests.duplicated().sum()
spellings = guests["city"].nunique()

print(missing_emails)
print(copies)
print(spellings)
