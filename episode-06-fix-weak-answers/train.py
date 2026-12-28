import json, sys
from datasets import Dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer
from data import load

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
RULES = open("short.txt").read().strip()

def lesson(r):
    text = json.dumps(r["answer"])
    return {
        "prompt": [
            {"role": "system",
             "content": RULES},
            {"role": "user",
             "content": r["order"]}],
        "completion": [
            {"role": "assistant",
             "content": text}]}

def lessons(name):
    rows = [lesson(r) for r in load(name)]
    return Dataset.from_list(rows)

settings = SFTConfig(
    output_dir=sys.argv[1],
    num_train_epochs=3,
    learning_rate=2e-4,
    per_device_train_batch_size=8,
    eval_strategy="epoch",
    logging_steps=10,
    seed=7, bf16=False,
    save_strategy="no",
    report_to="none")

notes = LoraConfig(
    r=16, lora_alpha=32,
    target_modules="all-linear",
    task_type="CAUSAL_LM")

trainer = SFTTrainer(
    model=NAME, args=settings,
    train_dataset=lessons("practice.jsonl"),
    eval_dataset=lessons("checking.jsonl"),
    peft_config=notes)
trainer.train()
trainer.save_model(sys.argv[1])
