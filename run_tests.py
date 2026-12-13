import sys
from evaluation import evaluate
from rag import RAGChatbot, load_data

provider = sys.argv[1] if len(sys.argv) > 1 else "Groq"
results, summary = evaluate(RAGChatbot(load_data("data/college_faq.csv")), provider=provider)
columns = list(results[0]) + ["Grounded?"]
lines = ["# Test report", "", f"LLM provider: {provider}", ""]
lines += [f"- {label}: {value}" for label, value in summary.items()]
lines += ["", "| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
for r in results:
    cells = [str(v).replace("\n", " ").replace("|", "/") for v in r.values()]
    lines.append("| " + " | ".join(cells + [""]) + " |")
with open("test_report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("Saved test_report.md")
