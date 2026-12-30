def make_prompt(topic, audience, max_words):
    return (f"Explain {topic} in plain English for {audience}.\n"
            "Use one analogy and one code example.\n"
            f"Max {max_words} words.")

print(make_prompt("lists", "someone who knows basic Python", 100))
