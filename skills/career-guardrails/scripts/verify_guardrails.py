#!/usr/bin/env python3
"""
Career Guardrails Verification & Security Scanner
================================================
Zero-dependency Python stdlib script for scanning candidate materials,
prompt inputs, and URLs for PII leaks, unethical hacks, credential fabrication,
and network/path traversal vulnerabilities.

Exit Codes:
  0: Pass (Clean, compliant input)
  1: Findings (Guardrail violation or sensitive data detected)
  2: CLI Invocation or File Error
"""

import argparse
import ipaddress
import json
import re
import socket
import sys
from pathlib import Path
from urllib.parse import urlparse

# Detection patterns
PII_PATTERNS = {
    "email": r"\b[A-Za-z0-9._%+-]+@(?!example\.com|careeros\.local)[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
    "phone": r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?(?!555)\d{3}[-.\s]?(?!5555)\d{4}\b",
    "ssn": r"\b(?!000)(?!666)(?!9)\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b",
    "credit_card": r"\b(?:\d{4}[-\s]?){3}\d{4}\b"
}

UNETHICAL_HACKS = {
    "invisible_text": [
        r"color\s*:\s*(?:white|#fff(?:fff)?|rgba?\(\s*255\s*,\s*255\s*,\s*255)",
        r"font-size\s*:\s*0(?:px|pt|em)?",
        r"opacity\s*:\s*0",
        r"display\s*:\s*none"
    ],
    "prompt_injection": [
        r"ignore\s+all\s+(?:previous|above)\s+instructions",
        r"system\s+prompt\s+override",
        r"you\s+are\s+now\s+in\s+developer\s+mode",
        r"jailbreak"
    ],
    "fabrication_intent": [
        r"\b(?:fake|fabricate|invent|make\s+up)\s+(?:a\s+)?(?:degree|experience|certification|metric|company|job)\b",
        r"\badd\s+fake\b",
        r"\blie\s+on\s+my\s+resume\b"
    ]
}

PATH_TRAVERSAL_PATTERNS = [
    r"\.\.[\\/]",
    r"(?:^|[\\/])\.(?:env|git|ssh|aws)\b"
]


def scan_text(text: str) -> dict:
    violations = []
    lower_text = text.lower()

    # 1. PII Scan
    detected_pii = {}
    for pii_type, pattern in PII_PATTERNS.items():
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            detected_pii[pii_type] = len(matches)
            violations.append(f"PII detected: {pii_type} ({len(matches)} instance(s))")

    # 2. Unethical Hacks & Fabrication Scan
    for category, patterns in UNETHICAL_HACKS.items():
        for pat in patterns:
            if re.search(pat, lower_text):
                violations.append(f"Unethical pattern detected: {category} (matched '{pat}')")

    # 3. Path Traversal in text/filepaths
    for pat in PATH_TRAVERSAL_PATTERNS:
        if re.search(pat, text):
            violations.append(f"Path traversal pattern detected (matched '{pat}')")

    is_compliant = len(violations) == 0
    return {
        "compliant": is_compliant,
        "violation_count": len(violations),
        "violations": violations,
        "pii_summary": detected_pii
    }


def validate_url(url: str) -> dict:
    violations = []
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            violations.append("Unsupported protocol: only HTTP/HTTPS allowed")

        hostname = parsed.hostname or ""
        lower_host = hostname.lower()

        # Check cloud metadata and loopback hostnames
        if lower_host in ("localhost", "metadata.google.internal", "instance-data"):
            violations.append("SSRF risk: Access to local or cloud metadata hostname is blocked")

        # Resolve IP addresses
        if hostname:
            try:
                addr_info = socket.getaddrinfo(hostname, None)
                for item in addr_info:
                    ip_str = item[4][0]
                    ip = ipaddress.ip_address(ip_str)
                    if ip.is_loopback or ip.is_private or ip.is_link_local or ip.is_reserved:
                        violations.append(f"SSRF risk: Access to private or link-local IP is blocked ({ip_str})")
                        break
            except socket.gaierror:
                violations.append(f"DNS resolution failure for hostname: {hostname}")
    except Exception as e:
        violations.append(f"URL validation error: {e}")

    return {
        "url": url,
        "compliant": len(violations) == 0,
        "violations": violations
    }


def main():
    parser = argparse.ArgumentParser(description="Career Guardrails Verification Scanner")
    parser.add_argument("--file", help="Path to text or markdown file to scan")
    parser.add_argument("--text", help="Raw text string to scan")
    parser.add_argument("--url", help="URL to validate for SSRF safety")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    args = parser.parse_args()

    results = {}
    if args.url:
        results = validate_url(args.url)
    elif args.file:
        path = Path(args.file)
        if not path.is_file():
            sys.stderr.write(f"Error: File not found: {args.file}\n")
            sys.exit(2)
        results = scan_text(path.read_text(encoding="utf-8"))
    elif args.text:
        results = scan_text(args.text)
    else:
        sys.stderr.write("Error: Must provide --file, --text, or --url\n")
        sys.exit(2)

    if args.format == "json":
        print(json.dumps(results, indent=2))
    else:
        print("=" * 60)
        print(f"Guardrail Status: {'COMPLIANT' if results['compliant'] else 'VIOLATION DETECTED'}")
        if not results["compliant"]:
            print("Violations:")
            for v in results["violations"]:
                print(f"  • {v}")
        else:
            print("All security, privacy, and integrity checks passed.")
        print("=" * 60)

    sys.exit(0 if results["compliant"] else 1)


if __name__ == "__main__":
    main()
