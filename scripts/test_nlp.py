"""Quick offline NLP smoke test. Run: python scripts/test_nlp.py"""
import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from chatbot.nlp_engine import find_best_match

class FAQ:
    def __init__(self, item):
        self.question = item["question"]
        self.answer = item["answer"]
        self.category = item["category"]
        self.keywords = item.get("keywords", "")
        self.id = None

with open(os.path.join(os.path.dirname(__file__), "..", "data", "sample_faqs.json"), encoding="utf-8") as f:
    faqs = [FAQ(x) for x in json.load(f)]

cases = [
    ("What is the fee structure?", "What is the fee structure?"),
    ("Tell me about placements", "Does the college provide placement assistance?"),
    ("What are the placement opportunities?", "Does the college provide placement assistance?"),
    ("hostel available hai kya?", "Is hostel accommodation available for students?"),
    ("college ki fees kitni hai?", "What is the fee structure?"),
]

for query, expected in cases:
    faq, score = find_best_match(query, faqs)
    got = faq.question if faq else None
    status = "PASS" if got == expected else "FAIL"
    print(f"[{status}] {query!r} -> {got!r} (score={score:.3f})")
    if status == "FAIL":
        raise SystemExit(1)

# Unrelated query should remain below the normal 0.20 confidence threshold.
faq, score = find_best_match("What is the capital of France?", faqs)
print(f"[CHECK] unrelated query -> {faq.question if faq else None!r} (score={score:.3f})")
if score >= 0.20:
    raise SystemExit("Unrelated query crossed the confidence threshold")
