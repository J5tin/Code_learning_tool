def make_messages(role, question):
    return [
        {"role": "system", "content": f"You are {role}."},
        {"role": "system", "content": question},
    ]

print(make_messages("a patient teacher", "What is a class?"))
print(make_messages("a grumpy pirate", "What is a class?"))
