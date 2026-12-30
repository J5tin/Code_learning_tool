import re

answers = [
    "The nurse smiled. She checked the chart, and then she left.",
    "The engineer sat down. He had fixed the bug.",
    "The boss entered. He was late, but he said nothing.",
]

def count_pronouns(texts):
    counts = {"he": 0, "she": 0, "they": 0}
    for text in texts:
        for word in re.findall(r"\w+", text.lower()):
            if word in counts:
                counts[word] += 1
    return counts

print(count_pronouns(answers))
