text = "the cat sat on the mat and the cat sat on the sofa and the cat sat on the mat ."

tokens = text.split()
counts = {}
for i in range(len(tokens) - 2):
    bigram = tokens[i] + " " + tokens[i + 1]
    following = counts.setdefault(bigram, {})
    following[tokens[i + 2]] = following.get(tokens[i + 2], 0) + 1

# Write your code here
