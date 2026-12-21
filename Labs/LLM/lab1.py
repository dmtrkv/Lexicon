import ollama

MODEL = "llama3.2:1b"

# Exercise 1
# Install Ollama with the install guide. In the terminal, run ollama pull llama3.2, then ollama run
# llama3.2. Ask the model three questions of your own. Type /bye to quit. Then run pip install
# ollama.
# Expected: The model answers in the terminal. ollama list shows llama3.2.
pass

# Exercise 2
# Your first Python call. Create lab.py, paste the header, and send the question 'Explain what a large
# language model is in two sentences.' with ollama.chat. Print response.message.content.
# Expected: A short explanation. The first call can take a few seconds while the model loads.
r = ollama.chat(model=MODEL, messages=[{
    "role": "user", 
    "content": "Explain what a large language model is in two sentences."}])
print(r.message.content)
# A large language model is a computer system that uses artificial intelligence to analyze 
# and generate human-like language, allowing it to understand, interpret, 
# and respond to a wide range of texts, including natural language, 
# with unprecedented accuracy and versatility. By training on vast amounts of text data, 
# large language models can learn patterns, relationships, and context 
# to generate coherent and meaningful text, often with a level of sophistication
#  and nuance that is typically difficult to achieve with traditional models.

# Exercise 3
# Tokens: the response also tells you how many tokens were used. Print
# response.prompt_eval_count (tokens in your prompt) and response.eval_count (tokens in the
# answer). Count the words in the answer with len(text.split()). About how many tokens per word?
# Expected: Roughly 1.3 tokens per English word. The prompt count is bigger than your question:
# the model's chat template adds tokens.
print("Prompt tokens: ", r.prompt_eval_count)
print("Answer tokens: ", r.eval_count)
print("Answer words: ", len(r.message.content.split()))

# Exercise 4
# Write a function ask(prompt, temperature=0.7) that sends a prompt and returns only the answer
# text. Pass the temperature with options={"temperature": temperature}. Test it.
# Expected: A greeting in three languages. You will use ask() in the rest of the lab.
def ask(prompt, temperature=0.7):
    r = ollama.chat(model=MODEL, 
                    messages=[{
                        "role": "user", 
                        "content": prompt}
                    ],
                    options={
                        "temperature": temperature
                    }
    )
    return r.message.content

print(ask("say hello in 3 languages", temperature=0.5))

# Exercise 5
# Temperature. Ask 'Suggest one name for a new bike shop. Answer with the name only.' three
# times with temperature 0, and three times with temperature 1.5. What do you notice?
# Expected: Temperature 0: the same name (or almost) every time. Temperature 1.5: different,
# sometimes strange names.
print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=0.0))
print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=0.0))
print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=0.0))
print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=1.5))
print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=1.5))
print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=1.5))

# Exercise 6
# Does the model remember? Call ask('My name is Alex.') and then ask('What is my name?').
# Explain the answer.
print(ask("My name is Alex."))
print(ask("What is my name?"))
# # No memory between the calls :/

# Exercise 7
# Knowledge cutoff. Ask 'What is the newest version of Python you know about?' and 'What
# happened in the news yesterday?'. Do the answers make sense? Why?
print(ask("What is the newest version of Python you know about?"))
print(ask("What happened in the news yesterday?"))
# # the model does not have access to realtime information

# Exercise 8
# Letters and tokens. Ask 'How many times does the letter r appear in the word strawberry?' a few
# times. Then count it with Python: 'strawberry'.count('r'). Why might the model get this wrong?
print(ask("How many times does the letter r appear in the word strawberry?")) # 3
print(ask("How many times does the letter r appear in the word strawberry?"))
print(ask("How many times does the letter r appear in the word strawberry?"))
# # The letter "r" appears twice in the word "strawberry". O_o
# # the model use tokens, not letters

# Exercise 9 · written answer
# Explain to a friend who doesn't code how a chatbot writes its answer. Use the words token, next
# token, training and temperature. Four or five sentences.
# # Model answers based on the training data.
# # It operates with tokens (not letters or words, 1 token ~ 1.3 word in English).
# # Each time the model tries to choose the 'best' next token.
# # Answers can be creative or not - higher temperature, more creativity.
