import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o") # encoding_for_model-> encode it

text = "Hey there! My name is Jeet Yadav"
tokens = enc.encode(text)

# Tokens: [25216, 1354, 0, 3673, 1308, 382, 4678, 292, 865, 110810]
print(f"Tokens: {tokens}")
decoded = enc.decode(tokens)
print(f"Decoded: {decoded}")