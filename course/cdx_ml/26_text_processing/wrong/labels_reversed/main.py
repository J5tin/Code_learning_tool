from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

messages = ["win money now", "free prize win", "claim your free money", "cheap prize now",
            "lunch at noon", "see you at the library", "homework for monday", "are you coming to lunch"]
labels = ["spam", "spam", "spam", "spam", "ok", "ok", "ok", "ok"]
new = ["free money for you", "lunch on monday"]

model = make_pipeline(CountVectorizer(), MultinomialNB())
model.fit(messages, labels[::-1])

predictions = model.predict(new)
print(predictions)
