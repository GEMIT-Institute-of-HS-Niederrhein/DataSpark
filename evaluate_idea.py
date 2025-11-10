#!/usr/bin/env python3
"""Quick CLI tool to evaluate a bio-economy idea via the n8n webhook and print a formatted report.

Usage:
  python evaluate_idea.py "My innovative algae packaging idea"
  python evaluate_idea.py -f path/to/idea.txt
"""
import argparse
import json
import sys
import textwrap
import requests
from typing import Any, Dict

WEBHOOK_URL = "http://localhost:5678/webhook/evaluate-idea"
TIMEOUT = 60

BAR_CHAR_FULL = "█"
BAR_CHAR_EMPTY = "░"

CRITERIA_ORDER = [
    "sustainability_impact",
    "market_viability",
    "technical_feasibility",
    "innovation_level",
    "scalability",
]

def fetch_evaluation(idea: str) -> Dict[str, Any]:
    try:
        resp = requests.post(WEBHOOK_URL, json={"idea": idea}, timeout=TIMEOUT)
        data = resp.json() if resp.content else {}
        if resp.status_code != 200:
            return {"error": f"HTTP {resp.status_code}", "details": data}
        return data
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}


def format_score_bar(score: float) -> str:
    try:
        s = float(score)
    except Exception:  # noqa: BLE001
        return "(n/a)"
    filled = BAR_CHAR_FULL * int(round(s))
    empty = BAR_CHAR_EMPTY * (10 - int(round(s)))
    return f"{s:.1f}/10 [{filled}{empty}]"


def wrap(text: str, width: int = 90) -> str:
    return "\n".join(textwrap.wrap(text, width=width))


def print_report(payload: Dict[str, Any]) -> None:
    if "error" in payload:
        print("❌ Evaluation failed:")
        print(json.dumps(payload, indent=2))
        return

    idea = payload.get("idea", "(unknown)")
    evaluation = payload.get("evaluation", {})

    print("=" * 100)
    print("Bio-Economy Idea Evaluation Report")
    print("=" * 100)
    print(f"Idea: {idea}\n")

    overall = evaluation.get("overall_score")
    print(f"Overall Score: {overall if overall is not None else 'n/a'} / 10\n")

    criteria = evaluation.get("criteria_scores", {})
    if isinstance(criteria, dict) and criteria:
        print("Criteria Scores:")
        for key in CRITERIA_ORDER:
            if key in criteria:
                print(f"  {key.replace('_',' ').title():<25} {format_score_bar(criteria[key])}")
        print("")

    def section(title: str, items: Any):
        if isinstance(items, list) and items:
            print(title + ":")
            for it in items:
                print(f"  • {it}")
            print("")

    section("Strengths", evaluation.get("strengths", []))
    section("Weaknesses", evaluation.get("weaknesses", []))
    section("Recommendations", evaluation.get("recommendations", []))

    detailed = evaluation.get("detailed_assessment")
    if detailed:
        print("Detailed Assessment:")
        print(wrap(detailed))
        print("")

    # Source summary
    sources = payload.get("sources", {})
    if sources:
        print("Sources Summary:")
        if "knowledge_base" in sources:
            kb = sources["knowledge_base"]
            if isinstance(kb, dict) and kb.get("results"):
                print(f"  Knowledge base results: {len(kb['results'])}")
        if "online" in sources:
            on = sources["online"]
            if isinstance(on, dict) and on.get("results"):
                print(f"  Online search results: {len(on['results'])}")
        print("")

    if evaluation.get("parse_error"):
        print("⚠️ NOTE: The LLM output could not be fully parsed; showing raw text.")
        raw_text = evaluation.get("raw_text", "")
        if raw_text:
            print(wrap(raw_text))
            print("")

    print("=" * 100)
    print("End of Report")
    print("=" * 100)


def main() -> None:
    ap = argparse.ArgumentParser(description="Evaluate a bio-economy idea via DataSpark n8n webhook.")
    ap.add_argument("idea", nargs="?", help="Idea text to evaluate")
    ap.add_argument("-f", "--file", help="Read idea text from file")
    args = ap.parse_args()

    if not args.idea and not args.file:
        ap.error("Provide an idea string or -f file path")

    idea_text = args.idea
    if args.file:
        try:
            idea_text = open(args.file, "r", encoding="utf-8").read().strip()
        except OSError as e:
            print(f"Failed to read file: {e}")
            sys.exit(1)

    if not idea_text:
        print("Idea text is empty.")
        sys.exit(1)

    result = fetch_evaluation(idea_text)
    print_report(result)

if __name__ == "__main__":
    main()
