#!/usr/bin/env python3
"""
Career Tools Requisition Inspector & CLI Helper
==============================================
Zero-dependency Python stdlib script for inspecting, parsing, and validating
job descriptions (JDs) and testing tool parameter contracts.

Exit Codes:
  0: Pass (Valid JD with all mandatory metadata fields)
  1: Findings (Missing key requisition fields)
  2: CLI Invocation or File Error
"""

import argparse
import json
import re
import sys
from pathlib import Path


MIN_JD_CHAR_LENGTH = int("120")
MAX_HEADER_SCAN_LINES = int("5")
DIVIDER_LENGTH = int("65")


def parse_requisition(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    lower_text = text.lower()

    # Extract Title
    title = "Unknown Requisition"
    for line in lines[:MAX_HEADER_SCAN_LINES]:
        if line.startswith("#"):
            title = line.lstrip("#").strip()
            break
        elif any(k in line.lower() for k in ["title:", "role:", "position:"]):
            title = line.split(":", 1)[1].strip()
            break

    # Extract Company
    company_match = re.search(r"(?:company|client|employer|organisation):\s*([^\n\r]+)", text, re.IGNORECASE)
    company = company_match.group(1).strip() if company_match else "Unspecified"

    # Extract Location & Remote Policy
    location_match = re.search(r"(?:location|lieu):\s*([^\n\r]+)", text, re.IGNORECASE)
    location = location_match.group(1).strip() if location_match else "Unspecified"

    remote_type = "On-site"
    if "full remote" in lower_text or "100% remote" in lower_text or "remote-first" in lower_text:
        remote_type = "Full Remote"
    elif "hybrid" in lower_text:
        remote_type = "Hybrid"
    elif "remote" in lower_text:
        remote_type = "Remote Flexible"

    # Extract Compensation / Rate
    rate_match = re.search(r"(?:rate|tjm|salary|compensation|budget):\s*([^\n\r]+)", text, re.IGNORECASE)
    compensation = rate_match.group(1).strip() if rate_match else "Negotiable / Market"

    # Extract Core Skills & Technologies
    tech_keywords = [
        "python", "aws", "kubernetes", "docker", "terraform", "react", "typescript",
        "sql", "llm", "genai", "ci/cd", "agile", "scrum", "safe", "fastapi", "golang",
        "java", "kafka", "snowflake", "databricks", "azure", "gcp", "pytorch"
    ]
    detected_skills = [skill for skill in tech_keywords if re.search(r"\b" + re.escape(skill) + r"\b", lower_text)]

    # Validate Completeness
    missing_fields = []
    if title == "Unknown Requisition":
        missing_fields.append("title")
    if company == "Unspecified":
        missing_fields.append("company")
    if len(detected_skills) == 0:
        missing_fields.append("skills")

    is_valid = len(missing_fields) == 0 and len(text) >= MIN_JD_CHAR_LENGTH

    return {
        "title": title,
        "company": company,
        "location": location,
        "remote_policy": remote_type,
        "compensation": compensation,
        "detected_skills": detected_skills,
        "content_length": len(text),
        "missing_fields": missing_fields,
        "is_valid": is_valid
    }


def main():
    parser = argparse.ArgumentParser(description="Career Tools Requisition Inspector")
    parser.add_argument("--jd", help="Path to job description markdown or text file")
    parser.add_argument("--text", help="Raw job description text")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    args = parser.parse_args()

    content = ""
    if args.jd:
        path = Path(args.jd)
        if not path.is_file():
            sys.stderr.write(f"Error: JD file not found: {args.jd}\n")
            sys.exit(2)
        content = path.read_text(encoding="utf-8")
    elif args.text:
        content = args.text
    else:
        sys.stderr.write("Error: Must provide --jd or --text\n")
        sys.exit(2)

    data = parse_requisition(content)

    if args.format == "json":
        print(json.dumps(data, indent=2))
    else:
        print("=" * DIVIDER_LENGTH)
        print(f"Requisition: {data['title']}")
        print(f"Company:     {data['company']}")
        print(f"Location:    {data['location']} ({data['remote_policy']})")
        print(f"Comp / Rate: {data['compensation']}")
        print(f"Skills ({len(data['detected_skills'])}): {', '.join(data['detected_skills']) or 'None'}")
        print(f"Status:      {'PASS (Structured JD)' if data['is_valid'] else 'FINDINGS (Missing fields: ' + ', '.join(data['missing_fields']) + ')'}")
        print("=" * DIVIDER_LENGTH)

    sys.exit(0 if data["is_valid"] else 1)


if __name__ == "__main__":
    main()
