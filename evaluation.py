"""Test cases and scoring, shared by the app and run_tests.py."""
from rag import FALLBACK

# question, expected answer, text a correct reply contains, expected dataset row
TESTS = [
    ("What courses are available?", "B.Tech, MBA, MCA", "MCA", 1),
    ("Which programs can students study?", "B.Tech, MBA, MCA", "MCA", 1),
    ("What is the admission eligibility for Computer Science?", "10+2, 60%, entrance score", "60", 2),
    ("How do I get admitted?", "Apply, exam, counselling", "exam", 3),
    ("What is the B.Tech tuition fee?", "INR 120000 per year", "120000", 4),
    ("Does the institution help students find jobs?", "Placement cell support", "placement", 8),
    ("When can I use the library?", "8 AM to 8 PM, Mon-Sat", "8 pm", 9),
    ("What is the hostel fee?", "INR 80000 per year", "80000", 7),
    ("What is the hostel fee for international students?", FALLBACK, FALLBACK, None),
    ("What scholarships are available?", FALLBACK, FALLBACK, None),
    ("Is there a swimming pool?", FALLBACK, FALLBACK, None),
    ("What is the weather today?", FALLBACK, FALLBACK, None),
]


def evaluate(bot, k=3, threshold=0.35, provider="Groq"):
    results, hits, ranks, passed = [], 0, 0.0, 0
    for question, expected, must, row in TESTS:
        found = bot.retrieve(question, k, threshold)
        reply, _ = bot.answer(question, k, threshold, provider)
        rows = [s["row"] for s in found]
        if row in rows:
            hits += 1
            ranks += 1 / (rows.index(row) + 1)
        ok = must.lower() in reply.lower().replace(",", "") or must in reply
        passed += ok
        results.append({
            "Question": question, "Expected": expected, "Actual": reply,
            "Retrieved rows (score)": ", ".join(f"{s['row']} ({s['score']:.2f})" for s in found) or "none",
            "Auto check": "Pass" if ok else "Fail",
        })
    answerable = sum(t[3] is not None for t in TESTS)
    summary = {
        f"Hit rate@{k}": f"{hits / answerable:.0%}",
        "Mean reciprocal rank": f"{ranks / answerable:.2f}",
        "Answer checks passed": f"{passed}/{len(TESTS)}",
    }
    return results, summary
