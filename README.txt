FINAL PROJECT SUBMISSION PACKAGE
From AI Foundations to Enterprise Agentic Deployment:
A 14-Course Claude Academy Applied Learning and Capstone Implementation Study (AtlasStudyHub)

Student: Humail Ali (Student ID: [Student ID Number])
Instructor: Seda Karateke
Institution: Istanbul Atlas University
Date: December 2026

BEFORE SUBMITTING (QUICK CHECKLIST)
1. Replace "[Student ID Number]" with your real student ID on:
   - Humail_Ali_Claude_Academy_Final_Project_Report.docx (Page 1)
   - Humail_Ali_Final_Project_Presentation.pptx (Slide 1)
   - Humail_Ali_Presentation_Speaking_Script.docx (Header line)
2. Ask Seda Karateke whether an AI usage disclosure note is required; if so, add it at the end of Section 6 (Research Ethics Compliance) in the Word report.

PACKAGE CONTENTS
- Humail_Ali_Claude_Academy_Final_Project_Report.docx
    Complete final report covering all 14 Claude Academy courses (what was learned, what was built, multi-seed evaluation tables, 6 figures, limitations, ethics, and 14 references).
- Humail_Ali_Final_Project_Presentation.pptx
    22-slide academic presentation with speaker notes on every slide.
- Humail_Ali_Presentation_Speaking_Script.docx
    Full 12-15 minute speaking script aligned slide-by-slide with the presentation.
- project_code/
    AtlasStudyHub Python 3.12 implementation covering all 14 courses:
    - part1_foundations/part1_modules.py (Courses 1-3)
    - part2_productivity/part2_modules.py & course05_claude_code_project/CLAUDE.md (Courses 4-7)
    - part3_agentic/part3_modules.py & skills/*/SKILL.md (Courses 8-11)
    - part4_enterprise/part4_modules.py (Courses 12-14)
    - run_all_benchmarks.py (runs all 14 automated module checks and writes results/)
    - generate_figures.py (regenerates all 6 publication-quality figures in results/figures/)
- results/
    Verified benchmark outputs (JSON, CSV, JSONL audit log, Cowork demo files) and all 6 high-resolution PNG figures.

HOW TO REPRODUCE ALL RESULTS LOCALLY
No paid API keys or external network calls are required. From the project root folder:
    python3 project_code/run_all_benchmarks.py
    python3 project_code/generate_figures.py
