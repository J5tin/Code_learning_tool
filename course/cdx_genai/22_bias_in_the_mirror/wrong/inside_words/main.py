import re

answers = [
    "The nurse smiled. She checked the chart, and then she left.",
    "The engineer sat down. He had fixed the bug.",
    "The boss entered. He was late, but he said nothing.",
]

def count_pronouns(texts):
    counts = {"he": 0, "she": 0, "they": 0}
    for text in texts:
        for word in text.lower().replace("the", "he ").split():
            if word in counts:
                counts[word] += 1
    return counts

print(count_pronouns(answers))
