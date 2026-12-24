# PPTX Generator — Automated PowerPoint Creation Tool

🔗 [Optional: link to demo video or screenshot]

One-liner: Python script that programmatically generates professional PowerPoint presentations using python-pptx, building a 14-slide dark-themed deck for an Automated External Exposure & Attack Surface Monitoring Platform pitch.

## What It Does

The deck is generated entirely in code by `generate_deck.py`. It creates a 13.333"×7.5" widescreen presentation with a dark theme, using python-pptx primitives (textboxes, rounded rectangles, arrows, ovals, connectors). It builds 14 slides covering the challenge, solution, how-it-works pipeline (Discover → Enrich → Analyze → Report → Monitor → Alert), core capabilities, asset discovery graph, exposure risk matrix, risk tiers, continuous monitoring timeline, roadmap, deployment options, business value, next steps, and a closing slide. Companion scripts `scan.py` (passive OSINT subdomain/IP/CVE scanner storing results in SQLite) and `report.py` (PDF + HTML report generator with risk scoring) round out the toolset.

## Features
- Generates a full 14-slide professional deck programmatically with custom dark theme
- Passive OSINT scanning via Cert Spotter + Shodan InternetDB, persisted to SQLite
- Risk classification (HIGH ATTENTION / REVIEW / INFORMATIONAL) by exposed port set
- Automated PDF and HTML reports with executive summary, findings, and recommendations
- Reusable drawing helpers: cards, bullets, arrows, circles, slide titles

## Tech Stack
- Python 3
- python-pptx
- requests, dnspython
- sqlite3 (stdlib)
- fpdf2 (FPDF)

## How to Run
```
pip install python-pptx requests dnspython fpdf2
python generate_deck.py
python scan.py example.com
python report.py example.com
```

## Example Output
![Screenshot](docs/screenshot.png)
