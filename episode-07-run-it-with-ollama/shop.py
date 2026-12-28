from ollama import chat

def ask(order, name="shop"):
    out = chat(model=name, messages=[
        {"role": "user", "content": order}])
    return out.message.content

if __name__ == "__main__":
    print(ask("3 kilo pyaaz, 1 packet namak"))
