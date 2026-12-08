
import tiktoken


encoding = tiktoken.get_encoding("cl100k_base")


texts = {
    "Text 1": "Hello, how are you?",
    "Text 2": "Python is a popular programming language.",
    "Text 3": "Artificial intelligence helps computers perform tasks that usually require human intelligence.",
    "Text 4": "Machine learning is a branch of artificial intelligence that allows systems to learn patterns from data and make predictions."
}

print("TOKEN COUNT RESULTS")
print("-" * 65)

for name, text in texts.items():
    tokens = encoding.encode(text)
    token_count = len(tokens)
    word_count = len(text.split())
    words_per_token = word_count / token_count

    print(f"\n{name}: {text}")
    print("Word count:", word_count)
    print("Token count:", token_count)
    print("Words per token:", round(words_per_token, 2))
