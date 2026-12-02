#!/usr/bin/env python3
"""
Career Coach Session Evaluator
==============================
Zero-dependency Python stdlib script for validating career coaching outputs,
interview answers (STAR method), and recommendation structures (5 Pillars).

Exit Codes:
  0: Pass (Score >= 80%)
  1: Findings / Gaps detected (Score < 80%)
  2: CLI Invocation or File Error
"""

import argparse
import json
import re
import sys
from pathlib import Path

PASS_THRESHOLD = 80.0

STAR_PATTERNS = {
    "situation": [r"\bsituation\b", r"\bcontext\b", r"\bbackground\b", r"\bwhen\b"],
    "task": [r"\btask\b", r"\bobjective\b", r"\bgoal\b", r"\bchallenge\b", r"\bresponsibility\b"],
    "action": [r"\baction\b", r"\barchitected\b", r"\bled\b", r"\bimplemented\b", r"\bengineered\b", r"\bdeployed\b"],
    "result": [r"\bresult\b", r"\boutcome\b", r"\bmetric\b", r"\bincreased\b", r"\breduced\b", r"\bsaved\b", r"%", r"\$"]
}

FIVE_PILLARS = {
    "why": [r"\bwhy it matters\b", r"\brationale\b", r"\bmarket mechanics\b"],
    "how": [r"\bhow it improves\b", r"\bhiring outcome\b", r"\bcallback\b"],
    "priority": [r"\bpriority\b", r"\bcritical\b", r"\bhigh\b", r"\bmedium\b", r"\blow\b"],
    "impact": [r"\bexpected impact\b", r"\bscore bump\b", r"\bconversion\b"],
    "time": [r"\btime required\b", r"\beffort\b", r"\bmins?\b", r"\bhours?\b"]
}


def evaluate_coaching_text(text: str) -> dict:
    lower_text = text.lower()
    
    # 1. STAR Evaluation
    star_scores = {}
    for stage, patterns in STAR_PATTERNS.items():
        found = any(re.search(pat, lower_text) for pat in patterns)
        star_scores[stage] = 25.0 if found else 0.0
    star_total = sum(star_scores.values())

    # 2. 5-Pillars Evaluation
    pillar_scores = {}
    for pillar, patterns in FIVE_PILLARS.items():
        found = any(re.search(pat, lower_text) for pat in patterns)
        pillar_scores[pillar] = 20.0 if found else 0.0
    pillar_total = sum(pillar_scores.values())

    # 3. Tone & Cliché Evaluation (penalize hollow corporate clichés)
    cliches = [
        "passionate results-driven",
        "hardworking team player",
        "synergized cross-functional paradigms",
        "sky is the limit",
        "detail-oriented professional"
    ]
    detected_cliches = [c for c in cliches if c in lower_text]
    cliche_penalty = min(len(detected_cliches) * 15.0, 30.0)

    # 4. Quantified Metrics Bonus
    has_metrics = bool(re.search(r"(\d+%\b|\$\d+|\d+\+?\s*(users|squads|engineers|teams|projects|months|days))", lower_text))
    metric_score = 100.0 if has_metrics else 50.0

    # Determine primary artifact type
    is_star = star_total >= 50.0 or any(k in lower_text for k in ["interview", "behavioral", "star"])
    composite_score = (star_total * 0.7 + metric_score * 0.3) if is_star else (pillar_total * 0.7 + metric_score * 0.3)
    composite_score = max(0.0, composite_score - cliche_penalty)

    return {
        "score": round(composite_score, 1),
        "evaluation_type": "STAR_Interview" if is_star else "5_Pillar_Recommendation",
        "star_breakdown": star_scores,
        "pillar_breakdown": pillar_scores,
        "metrics_detected": has_metrics,
        "detected_cliches": detected_cliches,
        "passed": composite_score >= PASS_THRESHOLD
    }


def main():
    parser = argparse.ArgumentParser(description="Career Coach Session Evaluator")
    parser.add_argument("--file", help="Path to coaching session text or markdown file")
    parser.add_argument("--text", help="Raw coaching text to evaluate")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    args = parser.parse_args()

    content = ""
    if args.file:
        path = Path(args.file)
        if not path.is_file():
            sys.stderr.write(f"Error: File not found: {args.file}\n")
            sys.exit(2)
        content = path.read_text(encoding="utf-8")
    elif args.text:
        content = args.text
    else:
        sys.stderr.write("Error: Must provide --file or --text\n")
        sys.exit(2)

    result = evaluate_coaching_text(content)

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print("=" * 60)
        print(f"Coaching Evaluation Score: {result['score']}% ({'PASS' if result['passed'] else 'NEEDS_WORK'})")
        print(f"Artifact Type: {result['evaluation_type']}")
        print(f"Quantified Metrics: {'Present' if result['metrics_detected'] else 'Missing (Add %, $, or numbers)'}")
        if result["detected_cliches"]:
            print(f"Clichés Detected (Banned): {', '.join(result['detected_cliches'])}")
        print("=" * 60)

    sys.exit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
