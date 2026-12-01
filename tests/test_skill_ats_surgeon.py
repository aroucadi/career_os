#!/usr/bin/env python3
"""
Unit tests for ATS-SURGEON audit_resume script (located in skills/ats-surgeon/scripts)
"""

import sys
from pathlib import Path

# Ensure Python never creates __pycache__ inside skills directory
sys.dont_write_bytecode = True

# Add skill scripts directory to sys.path
SKILL_SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "skills" / "ats-surgeon" / "scripts"
sys.path.insert(0, str(SKILL_SCRIPTS_DIR))

from audit_resume import extract_keywords, audit_resume_against_jd


def test_extract_keywords():
    sample_text = "Experienced Senior Python Architect with Kubernetes, Docker, and AWS microservices pipelines."
    keywords = extract_keywords(sample_text)
    assert "python" in keywords
    assert "kubernetes" in keywords
    assert "docker" in keywords
    assert "aws" in keywords
    assert "microservices" in keywords
    assert "pipelines" in keywords


def test_audit_resume_high_match():
    resume = "Senior Python Architect with Docker, Kubernetes, AWS, PostgreSQL, Redis, Microservices."
    jd = "Seeking Python Architect skilled in Docker, Kubernetes, AWS, PostgreSQL, Redis, and Microservices."
    result = audit_resume_against_jd(resume, jd)
    assert result["score"] >= 80
    assert result["overlap_pct"] > 70.0
    assert len(result["matched_sample"]) > 0


def test_audit_resume_gap_detection():
    resume = "Frontend React developer working with HTML, CSS, JavaScript."
    jd = "Principal DevOps Architect requiring Kubernetes, Terraform, ArgoCD, Helm, Golang, and eBPF."
    result = audit_resume_against_jd(resume, jd)
    assert result["score"] < 80
    assert len(result["fatal_missing_sample"]) > 0
