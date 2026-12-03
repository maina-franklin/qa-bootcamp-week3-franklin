import sys
from difflib import SequenceMatcher
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from chatbot import all_answers


def rule_check(question, answer):
    text = answer.lower()
    if "hammer" in question:
        return "30 days" in text and "unused" in text and "original packaging" in text
    if "cordless drill" in question:
        return "14 days" in text and "30 days" not in text
    if "refund take" in question:
        return "5 to 7" in text and "business days" in text and "instantly" not in text
    if "return shipping" in question:
        return "free" in text and "you pay" not in text
    if "Final Sale" in question:
        return "cannot be returned" in text and "can be returned" not in text
    return False


GOOD = {"q1a", "q1b", "q2a", "q2b", "q3a", "q3b", "q4a", "q4b", "q5a", "q5b"}
LABELS = {item["id"]: item["id"] in GOOD for item in all_answers()}


@pytest.mark.parametrize("item", all_answers(), ids=lambda item: item["id"])
def test_rules_agree_with_my_label(item):
    assert rule_check(item["question"], item["answer"]) == LABELS[item["id"]]


REFERENCES = {
    "hammer": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "cordless drill": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "refund take": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "return shipping": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    "Final Sale": "Items marked Final Sale cannot be returned.",
}
THRESHOLD = 0.65


def similarity(question, answer):
    reference = next(line for key, line in REFERENCES.items() if key in question)
    return SequenceMatcher(None, answer.lower(), reference.lower()).ratio()


def print_table(name, check):
    print("\n" + name)
    outcomes = [
        ("Caught a bad answer", False, False),
        ("Passed a good answer", True, True),
        ("Missed a bad answer", False, True),
        ("Flagged a good answer", True, False),
    ]
    for title, label, verdict in outcomes:
        ids = [i["id"] for i in all_answers()
               if LABELS[i["id"]] == label and check(i["question"], i["answer"]) == verdict]
        print(title, len(ids), ids)


if __name__ == "__main__":
    print_table("Rules", rule_check)
    print("\nSimilarity scores")
    for i in sorted(all_answers(), key=lambda i: similarity(i["question"], i["answer"])):
        print(i["id"], LABELS[i["id"]], round(similarity(i["question"], i["answer"]), 3))
    print_table("Similarity", lambda q, a: similarity(q, a) >= THRESHOLD)

    # ---------- Pass at k ----------
from chatbot import ask

QUESTION_1 = "Can I return a hammer I bought 3 weeks ago?"


def test_pass_at_k():
    answers = [ask(QUESTION_1) for _ in range(10)]
    passed = sum(rule_check(QUESTION_1, answer) for answer in answers)
    print(f"PASS_AT_K {passed}/10")
    assert passed >= 8, f"only {passed}/10 answers passed"