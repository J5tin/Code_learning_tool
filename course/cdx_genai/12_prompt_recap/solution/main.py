template = """You are a travel planner who writes short, clear plans.

Example:
CITY: Paris
DAY 1: The Louvre in the morning, a walk along the Seine at night.

Now make a plan for {city}, for {days} days.
Use the form of the example. Max 100 words."""

print(template.format(city="Oslo", days=3))
