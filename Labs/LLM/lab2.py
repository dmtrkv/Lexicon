from pathlib import Path
import ollama

MODEL = "llama3.2:1b"
DATA = Path(__file__).parent  # the folder this .py file is in


def ask(prompt, system=None, temperature=0.7):
    """Send one prompt to the model and return the answer as text."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    response = ollama.chat(
        model=MODEL, messages=messages, options={"temperature": temperature}
    )
    return response.message.content


# Exercise 1
# Vague or specific? Ask 'Write about bikes.' and then a specific prompt: who it's for, what to
# include, how long, and in which format. Compare the two answers.
vague = "Write about bikes."
# print("VAGUE:", print(ask(vague))) # long & general

specific = """
    Write about bikes for someone who is thinking about buying their first bike.
    Include practical advice about choosing a bike.
    Give exactly 3 short, useful tips.
    Use a numbered list.
"""
# print("SPECIFIC:", ask(specific)) # list of 3 advices

# Exercise 2
# The system prompt. Ask 'Can I rent a bike for my 10-year-old?' without a system prompt, then
# with system="You are a friendly support agent for Brightline Bikes, a bike rental shop. Answer in
# at most 2 sentences.". What changes?
prompt = "Can I rent a bike for my 10-year-old?"
# print("WITHOUT SYSTEM:", ask(prompt))  # long & general

system = """
    You are a friendly support agent for Brightline Bikes,
    a bike rental shop. Answer in at most 2 sentences.
"""
# print("WITH SYSTEM:", ask(prompt, system=system))  # short & friendly

# Exercise 3
# Give the model the facts. Read brightline/rental_prices.txt into a string. Put it in the prompt
# between ### markers, and ask how much an e-bike costs for 3 days. Check the answer yourself
# with the price list.
prices = (DATA / "brightline" / "rental_prices.txt").read_text()
prompt = f"""
    Use the following rental price information:
    ###
    {prices}
    ###
    How much does an e-bike cost for 3 days?
    Pay attention of the bike type.
    Include the discount in your calculation.
"""
# print(ask(prompt))  # 89.25 euro (3.2:1b - weird answers)

# Exercise 4
# Output format. With the same price list, ask for: a) the four bike types as a bullet list, b) a
# Markdown table with bike type and price per day, c) only the cheapest bike type, one word.
bullet_list_prompt = f"""
    Using the following price list:
    ###
    {prices}
    ###
    List the four bike types as a bullet list.
"""
print("BULLET LIST:", ask(bullet_list_prompt))

markdown_table_prompt = f"""
    Using the following price list:
    ###
    {prices}
    ###
    Create a markdown table with bike type and price per day.
"""
print("MARKDOWN TABLE:", ask(markdown_table_prompt))

cheapest_bike_prompt = f"""
    Using the following price list:
    ###
    {prices}
    ###
    What is the cheapest bike type?
    Answer with only one word.
"""
print("CHEAPEST:", ask(cheapest_bike_prompt))  # Kids
