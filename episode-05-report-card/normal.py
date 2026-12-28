import sys
from model import ai, ask

if len(sys.argv) > 1:
    ai.model.load_adapter(sys.argv[1])
for question in [
        "What is the capital of India?",
        "How many days are in a week?",
        "Write one short line about rain."]:
    print(question)
    print("  ", ask("You are a helpful"
                    " assistant.", question))
