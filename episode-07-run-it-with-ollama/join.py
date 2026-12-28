import sys
from peft import PeftModel
from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
book = AutoModelForCausalLM.from_pretrained(
    NAME, dtype="float16")
notes = PeftModel.from_pretrained(
    book, sys.argv[1])
shop = notes.merge_and_unload()
shop.save_pretrained("shop-model")
words = AutoTokenizer.from_pretrained(NAME)
words.save_pretrained("shop-model")
print("Saved in the folder shop-model")
