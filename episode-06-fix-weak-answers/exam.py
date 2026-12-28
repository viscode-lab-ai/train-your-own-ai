import sys
from check import marks
from data import load, save
from model import ai, ask

notes = "none, the old model"
if len(sys.argv) > 3:
    notes = sys.argv[3]
    ai.model.load_adapter(notes)
print("Notes:", notes)

rules = open(sys.argv[1]).read().strip()
paper = "exam.jsonl"
if len(sys.argv) > 4:
    paper = sys.argv[4]
print("Exam:", paper)
exam = load(paper)
total = [0, 0, 0]
for q in exam:
    q["got"] = ask(rules, q["order"])
    q["marks"] = marks(q["got"], q["answer"])
    for i in range(3):
        total[i] += q["marks"][i]

print("Correct form:      ", total[0])
print("Correct items:     ", total[1])
print("Completely correct:", total[2])
print("Orders:            ", len(exam))
save(sys.argv[2], exam)
