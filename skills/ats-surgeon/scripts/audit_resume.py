#!/usr/bin/env python3
"""
ATS-SURGEON: Deterministic Resume & Job Description Keyword Audit Script
========================================================================
Zero-dependency Python 3 stdlib verification script.
Evaluates keyword overlap, surfaces missing skills, and computes ATS fit score.

Exit Codes:
  0: Score >= 80% (Pass / Strong ATS alignment)
  1: Score < 80%  (Findings / Remediation recommended)
  2: CLI Invocation or File Error
"""

import argparse
import json
import re
import sys
from pathlib import Path

# Scoring and extraction threshold constants
MIN_KEYWORD_LENGTH = 3
MAX_KEYWORD_LENGTH = 24
PASSING_SCORE_THRESHOLD = 80
MAX_SCORE = 100
MIN_SCORE = 0
OVERLAP_WEIGHT_MULTIPLIER = 1.1
SAMPLE_MATCHED_LIMIT = 15
SAMPLE_MISSING_LIMIT = 12
PERCENT_MULTIPLIER = 100.0
ROUND_DECIMAL_DIGITS = 1
JSON_INDENT_SPACES = 2
TERMINAL_BORDER_WIDTH = 70

# Process exit codes
EXIT_CODE_PASS = 0
EXIT_CODE_FINDINGS = 1
EXIT_CODE_ERROR = 2

# Common high-value technical & domain keywords regex patterns
STOP_WORDS = {
    "and", "the", "to", "of", "a", "in", "for", "is", "on", "that", "by", "this",
    "with", "i", "you", "it", "not", "or", "be", "are", "from", "at", "as", "your",
    "all", "have", "new", "more", "an", "was", "we", "will", "home", "can", "us",
    "about", "if", "page", "my", "has", "search", "free", "but", "our", "one", "other",
    "do", "no", "information", "time", "they", "site", "he", "up", "may", "what",
    "which", "their", "news", "out", "use", "any", "there", "see", "only", "so", "his",
    "when", "contact", "here", "business", "who", "web", "also", "now", "help", "get",
    "pm", "view", "online", "c", "e", "first", "am", "been", "would", "how", "were",
    "me", "s", "services", "some", "these", "click", "its", "like", "service", "x",
    "than", "find", "price", "date", "back", "top", "people", "had", "list", "name",
    "just", "over", "state", "year", "day", "into", "email", "two", "health", "n",
    "world", "re", "next", "used", "go", "b", "work", "last", "most", "products", "music",
    "buy", "data", "make", "them", "should", "product", "system", "post", "her", "city",
    "t", "add", "policy", "number", "such", "please", "available", "copyright", "support",
    "message", "after", "best", "software", "then", "jan", "good", "video", "well", "d",
    "where", "info", "rights", "public", "books", "high", "school", "through", "m",
    "each", "links", "she", "review", "years", "order", "very", "privacy", "book",
    "items", "company", "r", "group", "sex", "need", "many", "user", "said", "de",
    "does", "set", "under", "general", "research", "university", "january", "mail",
    "full", "map", "reviews", "program", "life"
}


def extract_keywords(text: str) -> set:
    """Extracts distinctive technical terms and alphanumeric keywords."""
    words = re.findall(rf"\b[A-Za-z0-9][A-Za-z0-9+#.-]{{1,{MAX_KEYWORD_LENGTH}}}\b", text.lower())
    return {w for w in words if len(w) >= MIN_KEYWORD_LENGTH and w not in STOP_WORDS}


def audit_resume_against_jd(resume_text: str, jd_text: str) -> dict:
    """Computes keyword overlap, category breakdown, and fatal gaps."""
    resume_kw = extract_keywords(resume_text)
    jd_kw = extract_keywords(jd_text)

    if not jd_kw:
        return {"score": MAX_SCORE, "overlap_pct": PERCENT_MULTIPLIER, "matched": [], "missing": []}

    matched = sorted(list(jd_kw.intersection(resume_kw)))
    missing = sorted(list(jd_kw.difference(resume_kw)))

    overlap_pct = (len(matched) / len(jd_kw)) * PERCENT_MULTIPLIER
    # Weighted ATS score
    score = int(min(MAX_SCORE, max(MIN_SCORE, overlap_pct * OVERLAP_WEIGHT_MULTIPLIER)))

    return {
        "score": score,
        "overlap_pct": round(overlap_pct, ROUND_DECIMAL_DIGITS),
        "total_jd_keywords": len(jd_kw),
        "matched_count": len(matched),
        "missing_count": len(missing),
        "matched_sample": matched[:SAMPLE_MATCHED_LIMIT],
        "fatal_missing_sample": missing[:SAMPLE_MISSING_LIMIT]
    }


def main():
    parser = argparse.ArgumentParser(description="Deterministic ATS Keyword Audit Tool")
    parser.add_argument("--resume", required=True, help="Path to resume Markdown or text file")
    parser.add_argument("--jd", required=True, help="Path to Job Description file")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format")

    args = parser.parse_args()

    resume_path = Path(args.resume)
    jd_path = Path(args.jd)

    if not resume_path.exists():
        print(f"Error: Resume file not found at {args.resume}", file=sys.stderr)
        sys.exit(EXIT_CODE_ERROR)

    if not jd_path.exists():
        print(f"Error: JD file not found at {args.jd}", file=sys.stderr)
        sys.exit(EXIT_CODE_ERROR)

    resume_content = resume_path.read_text(encoding="utf-8", errors="ignore")
    jd_content = jd_path.read_text(encoding="utf-8", errors="ignore")

    result = audit_resume_against_jd(resume_content, jd_content)

    if args.format == "json":
        print(json.dumps(result, indent=JSON_INDENT_SPACES))
    else:
        border = "=" * TERMINAL_BORDER_WIDTH
        sub_border = "-" * TERMINAL_BORDER_WIDTH
        print(border)
        print("ATS-SURGEON: DETERMINISTIC KEYWORD ALIGNMENT AUDIT")
        print(border)
        print(f"Resume Source : {resume_path.name}")
        print(f"Target JD     : {jd_path.name}")
        print(f"ATS Fit Score : {result['score']}% (Keyword Overlap: {result['overlap_pct']}%)")
        print(f"Matched Terms : {result['matched_count']} / {result['total_jd_keywords']}")
        print(sub_border)
        print(f"Matched Sample: {', '.join(result['matched_sample'])}")
        print(f"Missing Gaps  : {', '.join(result['fatal_missing_sample'])}")
        print(border)

    # Return exit code 0 if score >= 80%, else 1
    sys.exit(EXIT_CODE_PASS if result["score"] >= PASSING_SCORE_THRESHOLD else EXIT_CODE_FINDINGS)


if __name__ == "__main__":
    main()
