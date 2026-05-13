import json
from tabulate import tabulate

QUERIES = [
    "How does the system handle peak load?",
    "What similarity metric is used for search?",
    "How do I deploy this to Google Cloud?",
]

class Benchmarker:
    def __init__(self, retriever):
        self.retriever = retriever

    def run(self):
        report = {}
        for query in QUERIES:
            print(f"\nQuery: {query}")
            a = self.retriever.strategy_a(query)
            b = self.retriever.strategy_b(query)
            report[query] = {"strategy_a": a, "strategy_b": b}
            rows = []
            for i in range(3):
                rows.append([
                    i+1,
                    f"{a[i]['score']} | {a[i]['text'][:50]}...",
                    f"{b[i]['score']} | {b[i]['text'][:50]}..."
                ])
            print(tabulate(rows, headers=["Rank","Strategy A","Strategy B"], tablefmt="grid"))
        return report

    def save(self, report):
        with open("benchmark_results.json", "w") as f:
            json.dump(report, f, indent=2)
        print("\nSaved to benchmark_results.json")