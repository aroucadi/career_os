# Charm VHS Terminal Recording Script for ATS-SURGEON
# Reproducible 20-second terminal demonstration
Output assets/demo.gif

Set FontSize 14
Set Width 1200
Set Height 640
Set Theme "Catppuccin Mocha"
Set Padding 20
Set PlaybackSpeed 1.0

# 1. Clean terminal header
Type "# CareerOS: Forensic ATS Audit & Surgical Resume Tailoring"
Enter
Sleep 1s

# 2. Run deterministic ATS audit script on candidate resume against target JD
Type "python skills/ats-surgeon/scripts/audit_resume.py --resume resumes/sample_resume.md --jd 07_TARGET_JDS/JD_30_Transformation_Coach_AI_Agile.md"
Enter
Sleep 4s

# 3. Compile tailored A4 PDF with headless Chromium
Type "python -m engine.compiler.pdf_compiler --html resumes/templates/resume_v15_template.html --output resumes/tailored/audit_verified_resume.pdf"
Enter
Sleep 3s

# 4. Show verified exit status and test suite integrity
Type "pytest tests/test_audit_flow.py -v"
Enter
Sleep 4s
