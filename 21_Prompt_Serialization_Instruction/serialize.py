messages = [
    {"role": "system", "content": "You are a helpful maths tutor."},
    {"role": "user",   "content": "What is 2 + 2?"},
]

def to_alpaca(messages):
    system = next(m["content"] for m in messages if m["role"] == "system")
    user   = next(m["content"] for m in messages if m["role"] == "user")
    return f"### Instruction:\n{system}\n\n### Input:\n{user}\n\n### Response:\n"

def to_chatml(messages):
    text = ""
    for m in messages:
        text += f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    return text + "<|im_start|>assistant\n"      # open turn for the model

def to_llama2(messages):
    system = next(m["content"] for m in messages if m["role"] == "system")
    user   = next(m["content"] for m in messages if m["role"] == "user")
    return f"<s>[INST] <<SYS>>\n{system}\n<</SYS>>\n\n{user} [/INST]"

for name, fn in [("Alpaca", to_alpaca), ("ChatML", to_chatml), ("Llama 2", to_llama2)]:
    print(f"===== {name} =====")
    print(fn(messages))
