"""Small transparent fictional retrieval regression benchmark, not external validation."""
import json
from assistant import BaselineIndex, Index, chunk_pages

PAGES = [
    "Annual leave allowance is twenty-five days. Submit vacation requests to the team manager.",
    "Report IT incidents to the helpdesk. Password resets require identity verification.",
    "The office opens at 08:00 and closes at 17:00 on weekdays.",
    "Invoices must include a purchase order number. Payment terms are thirty days.",
    "Visitors must sign in at reception and wear a visitor badge.",
    "Expense claims require receipts. Submit travel reimbursement through the finance portal.",
    "Equipment inspections occur monthly. Report unusual vibration to maintenance.",
    "Backup copies of project files are created every night and retained for thirty days.",
]
QUESTIONS = [
    ("annual leave allowance", 1), ("vacation requests", 1),
    ("password resets", 2), ("passwrd reset", 2),
    ("office opening hours", 3), ("office closes", 3),
    ("invoice purchase order", 4), ("payment terms", 4),
    ("visitor badge", 5), ("recepton visitors", 5),
    ("travel reimbursement", 6), ("expense receipts", 6),
    ("equipment vibration", 7), ("maintenence inspections", 7),
    ("backup copies", 8), ("retained project files", 8),
    ("xyzzy", None), ("quasars galaxies", None), ("what is the", None),
]

def evaluate(index):
    reciprocal_ranks = []
    top1 = top3 = rejected = unsupported = 0
    for question, expected in QUESTIONS:
        hits = index.search(question, k=3)
        pages = [p.page for p, _ in hits]
        if expected is None:
            unsupported += 1
            rejected += not hits
            continue
        top1 += bool(pages and pages[0] == expected)
        top3 += expected in pages
        reciprocal_ranks.append(1/(pages.index(expected)+1) if expected in pages else 0)
    n = len(reciprocal_ranks)
    return {"answerable_questions": n, "unsupported_questions": unsupported,
            "hit_at_1": top1/n, "hit_at_3": top3/n,
            "mrr_at_3": sum(reciprocal_ranks)/n,
            "unsupported_rejected": int(rejected)}

def run():
    passages = chunk_pages(PAGES, "Fictional handbook")
    return {"baseline": evaluate(BaselineIndex(passages)), "combined": evaluate(Index(passages))}

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
