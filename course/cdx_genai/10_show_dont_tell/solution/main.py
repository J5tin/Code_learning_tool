def few_shot(examples, question):
    blocks = [f"Input: {given}\nOutput: {wanted}" for given, wanted in examples]
    blocks.append(f"Input: {question}\nOutput:")
    return "\n\n".join(blocks)

print(few_shot([("happy", "sad"), ("hot", "cold")], "tall"))
