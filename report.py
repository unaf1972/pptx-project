"""
PDF + HTML Report Generator — Free Version
Prepared by: Nasir Naqvi
"""

import sqlite3
import json
from pathlib import Path
from datetime import datetime
from fpdf import FPDF

DB_PATH = Path("data/assets.db")
REPORTS_DIR = Path("reports")


# ---------- Colors ----------
DARK_BLUE  = (11, 18, 32)
MID_BLUE   = (37, 99, 235)
LIGHT_BLUE = (96, 165, 250)
RED        = (229, 62, 62)
ORANGE     = (245, 158, 11)
GREEN      = (34, 197, 94)
GREY       = (120, 130, 145)
WHITE      = (255, 255, 255)


# =========================================================
# PDF
# =========================================================
class Report(FPDF):
    def header(self):
        self.set_fill_color(*DARK_BLUE)
        self.rect(0, 0, 210, 30, "F")
        self.set_y(10)
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(*WHITE)
        self.cell(0, 10, "EXTERNAL SECURITY ASSESSMENT",
                  align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*LIGHT_BLUE)
        self.cell(0, 5, "Confidential - Prepared by Nasir Naqvi",
                  align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_y(35)
        self.set_text_color(0, 0, 0)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(*GREY)
        self.cell(0, 10, f"Page {self.page_no()} - Confidential",
                  align="C")


def add_section_title(pdf, text):
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(*MID_BLUE)
    pdf.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(*LIGHT_BLUE)
    pdf.set_line_width(0.5)
    pdf.line(pdf.l_margin, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(3)
    pdf.set_text_color(0, 0, 0)


def add_kv(pdf, key, value):
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(45, 6, f"{key}:", new_x="RIGHT")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, str(value), new_x="LMARGIN", new_y="NEXT")


def add_risk_bar(pdf, label, count, color):
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(*color)
    pdf.set_text_color(*WHITE)
    pdf.cell(45, 8, f"  {label}", fill=True, new_x="RIGHT")
    pdf.set_fill_color(240, 240, 245)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, f"  {count}", fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)


# =========================================================
# Risk logic
# =========================================================
def risk_label(ports):
    high_risk_ports = {
        21, 23, 445, 1433, 1521, 3306, 3389, 5432,
        5900, 6379, 9200, 27017,
    }
    review_ports = {22, 25, 110, 143, 2375, 2376}
    pset = set(ports)
    if pset & high_risk_ports:
        return "HIGH ATTENTION", RED
    if pset & review_ports:
        return "REVIEW", ORANGE
    return "INFORMATIONAL", GREEN


# =========================================================
# Data
# =========================================================
def load_data(domain=None):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    if domain:
        subs = conn.execute(
            "SELECT * FROM subdomains WHERE domain = ? ORDER BY subdomain",
            (domain,)).fetchall()
        ips = conn.execute(
            """SELECT i.* FROM ips i
               JOIN subdomains s ON s.subdomain = i.subdomain
               WHERE s.domain = ? ORDER BY i.subdomain""",
            (domain,)).fetchall()
    else:
        subs = conn.execute(
            "SELECT * FROM subdomains ORDER BY subdomain").fetchall()
        ips = conn.execute(
            "SELECT * FROM ips ORDER BY subdomain").fetchall()

    conn.close()
    return subs, ips


def compute_stats(subs, ips):
    total_ports = 0
    total_cves = 0
    unique_ips = set()
    high_count = 0
    review_count = 0
    info_count = 0

    for row in ips:
        ports = json.loads(row["ports"] or "[]")
        cves = json.loads(row["cves"] or "[]")
        total_ports += len(ports)
        total_cves += len(cves)
        unique_ips.add(row["ip"])
        label, _ = risk_label(ports)
        if label == "HIGH ATTENTION":
            high_count += 1
        elif label == "REVIEW":
            review_count += 1
        else:
            info_count += 1

    return {
        "total_ports": total_ports,
        "total_cves": total_cves,
        "unique_ips": unique_ips,
        "high": high_count,
        "review": review_count,
        "info": info_count,
    }


# =========================================================
# PDF builder
# =========================================================
def build_pdf(domain, subs, ips, stats):
    pdf = Report()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    add_kv(pdf, "Domain", domain)
    add_kv(pdf, "Report Date", now)
    add_kv(pdf, "Subdomains Found", len(subs))
    add_kv(pdf, "IP Addresses", len(ips))
    add_kv(pdf, "Unique IPs", len(stats["unique_ips"]))
    add_kv(pdf, "Open Ports", stats["total_ports"])
    add_kv(pdf, "Known CVEs", stats["total_cves"])

    add_section_title(pdf, "Executive Summary")
    pdf.set_font("Helvetica", "", 10)
    summary = (
        f"This report presents the results of a passive external "
        f"security assessment for {domain}. Public sources were used "
        f"to identify {len(subs)} subdomains and "
        f"{len(stats['unique_ips'])} unique IP addresses. "
        f"{stats['total_ports']} open ports were observed across the "
        f"discovered infrastructure, and {stats['total_cves']} known "
        f"CVEs were associated with these services. No active scanning "
        f"was performed."
    )
    pdf.multi_cell(0, 6, summary, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    add_section_title(pdf, "Risk Summary")
    add_risk_bar(pdf, "HIGH ATTENTION", stats["high"], RED)
    add_risk_bar(pdf, "REVIEW", stats["review"], ORANGE)
    add_risk_bar(pdf, "INFORMATIONAL", stats["info"], GREEN)

    add_section_title(pdf, "Discovered Subdomains")
    pdf.set_font("Helvetica", "", 9)
    for row in subs:
        pdf.cell(0, 6, f"  - {row['subdomain']}",
                 new_x="LMARGIN", new_y="NEXT")

    add_section_title(pdf, "Exposed Services")
    pdf.set_font("Helvetica", "", 9)
    seen = set()
    for row in ips:
        key = (row["subdomain"], row["ip"])
        if key in seen:
            continue
        seen.add(key)
        ports = json.loads(row["ports"] or "[]")
        cves = json.loads(row["cves"] or "[]")
        label, color = risk_label(ports)

        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(0, 6, f"{row['subdomain']}  ({row['ip']})",
                 new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*color)
        pdf.cell(0, 5, f"   Risk: {label}",
                 new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(0, 0, 0)
        port_str = ", ".join(str(p) for p in ports) if ports else "none"
        pdf.multi_cell(0, 5, f"   Open Ports: {port_str}",
                       new_x="LMARGIN", new_y="NEXT")
        if cves:
            pdf.multi_cell(0, 5, f"   CVEs: {', '.join(cves)}",
                           new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)

    add_section_title(pdf, "Recommendations")
    pdf.set_font("Helvetica", "", 10)
    recs = [
        "Review all internet-facing services and close any that are not required.",
        "Ensure remote access services (SSH, RDP) are protected with strong authentication.",
        "Verify that database services are not exposed to the public internet.",
        "Keep SSL/TLS certificates valid and monitor for upcoming expiry.",
        "Patch all systems associated with known CVEs identified in this report.",
        "Conduct periodic external exposure assessments to detect new risks.",
    ]
    for rec in recs:
        pdf.multi_cell(0, 6, f"  - {rec}", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(5)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(*GREY)
    pdf.multi_cell(
        0, 5,
        "This report was generated using passive reconnaissance from "
        "public sources only. No active scanning or exploitation was "
        "performed. Confidential - Do not distribute.",
        new_x="LMARGIN", new_y="NEXT")

    REPORTS_DIR.mkdir(exist_ok=True)
    safe_domain = domain.replace(".", "_")
    path = REPORTS_DIR / f"report_{safe_domain}.pdf"
    pdf.output(str(path))
    return path


# =========================================================
# HTML builder
# =========================================================
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Security Report - {domain}</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 40px 20px;
    background: #0b1220; color: #ffffff;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    line-height: 1.5;
  }}
  .container {{ max-width: 1100px; margin: 0 auto; }}
  .header {{
    border-bottom: 2px solid #2563eb;
    padding-bottom: 20px; margin-bottom: 30px;
  }}
  h1 {{ color: #60a5fa; margin: 0 0 8px 0; font-size: 28px; }}
  .subtitle {{ color: #b0b8c5; font-size: 14px; }}
  h2 {{
    color: #60a5fa; font-size: 20px;
    margin: 35px 0 15px 0;
    border-bottom: 1px solid #222e4a;
    padding-bottom: 8px;
  }}
  .meta-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 12px; margin: 20px 0;
  }}
  .meta-card {{
    background: #141e33; padding: 15px;
    border-radius: 8px; border: 1px solid #222e4a;
  }}
  .meta-label {{
    color: #b0b8c5; font-size: 11px;
    text-transform: uppercase; letter-spacing: 0.5px;
  }}
  .meta-value {{
    color: #fff; font-size: 22px; font-weight: bold;
    margin-top: 4px; word-break: break-word;
  }}
  .summary {{
    background: #141e33; padding: 20px;
    border-radius: 8px; border-left: 4px solid #2563eb;
    color: #e0e6f0; line-height: 1.7;
  }}
  .risk-bar {{
    padding: 14px 20px; margin: 8px 0;
    border-radius: 6px; display: flex;
    justify-content: space-between;
    font-weight: bold; font-size: 15px;
  }}
  .risk-bar.high {{ background: #e53e3e; }}
  .risk-bar.review {{ background: #f59e0b; }}
  .risk-bar.info {{ background: #22c55e; }}
  table {{
    width: 100%; border-collapse: collapse;
    background: #141e33; border-radius: 8px;
    overflow: hidden; margin-top: 10px;
  }}
  th {{
    background: #1e3a8a; padding: 12px;
    text-align: left; font-size: 12px;
    text-transform: uppercase; letter-spacing: 0.5px;
  }}
  td {{
    padding: 12px;
    border-bottom: 1px solid #222e4a;
    font-size: 13px; color: #e0e6f0;
    word-break: break-word;
  }}
  tr:last-child td {{ border-bottom: none; }}
  .badge {{
    padding: 4px 10px; border-radius: 4px;
    font-size: 10px; font-weight: bold;
    text-transform: uppercase;
    white-space: nowrap;
  }}
  .badge.high {{ background: #e53e3e; }}
  .badge.review {{ background: #f59e0b; }}
  .badge.info {{ background: #22c55e; }}
  .mono {{
    font-family: Consolas, "SF Mono", Monaco, monospace;
    font-size: 12px;
  }}
  ul.recs {{ list-style: none; padding: 0; }}
  ul.recs li {{
    background: #141e33; padding: 14px 20px;
    margin: 8px 0; border-radius: 6px;
    border-left: 3px solid #2563eb;
    color: #e0e6f0;
  }}
  .footer {{
    margin-top: 40px; padding-top: 20px;
    border-top: 1px solid #222e4a;
    color: #b0b8c5; font-size: 12px;
    text-align: center; line-height: 1.7;
  }}
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>External Security Assessment</h1>
    <div class="subtitle">Confidential &mdash; Prepared by Nasir Naqvi</div>
  </div>

  <div class="meta-grid">
    <div class="meta-card"><div class="meta-label">Domain</div><div class="meta-value">{domain}</div></div>
    <div class="meta-card"><div class="meta-label">Report Date</div><div class="meta-value">{date}</div></div>
    <div class="meta-card"><div class="meta-label">Subdomains</div><div class="meta-value">{sub_count}</div></div>
    <div class="meta-card"><div class="meta-label">Unique IPs</div><div class="meta-value">{ip_count}</div></div>
    <div class="meta-card"><div class="meta-label">Open Ports</div><div class="meta-value">{port_count}</div></div>
    <div class="meta-card"><div class="meta-label">Known CVEs</div><div class="meta-value">{cve_count}</div></div>
  </div>

  <h2>Executive Summary</h2>
  <div class="summary">{summary}</div>

  <h2>Risk Summary</h2>
  <div class="risk-bar high"><span>HIGH ATTENTION</span><span>{high_count}</span></div>
  <div class="risk-bar review"><span>REVIEW</span><span>{review_count}</span></div>
  <div class="risk-bar info"><span>INFORMATIONAL</span><span>{info_count}</span></div>

  <h2>Discovered Subdomains</h2>
  <table>
    <thead><tr><th>Subdomain</th></tr></thead>
    <tbody>{sub_rows}</tbody>
  </table>

  <h2>Exposed Services</h2>
  <table>
    <thead><tr><th>Subdomain</th><th>IP</th><th>Risk</th><th>Open Ports</th><th>CVEs</th></tr></thead>
    <tbody>{ip_rows}</tbody>
  </table>

  <h2>Recommendations</h2>
  <ul class="recs">{rec_items}</ul>

  <div class="footer">
    This report was generated using passive reconnaissance from public sources only.<br>
    No active scanning or exploitation was performed. Confidential &mdash; Do not distribute.
  </div>
</div>
</body>
</html>
"""


def build_html(domain, subs, ips, stats):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    sub_rows = "".join(
        f'<tr><td class="mono">{s["subdomain"]}</td></tr>' for s in subs
    )

    seen = set()
    ip_rows = ""
    for row in ips:
        key = (row["subdomain"], row["ip"])
        if key in seen:
            continue
        seen.add(key)
        ports = json.loads(row["ports"] or "[]")
        cves = json.loads(row["cves"] or "[]")
        label, _ = risk_label(ports)
        cls = {"HIGH ATTENTION": "high", "REVIEW": "review",
               "INFORMATIONAL": "info"}[label]
        port_str = ", ".join(str(p) for p in ports) if ports else "none"
        cve_str = ", ".join(cves) if cves else "none"
        ip_rows += (
            f'<tr>'
            f'<td class="mono">{row["subdomain"]}</td>'
            f'<td class="mono">{row["ip"]}</td>'
            f'<td><span class="badge {cls}">{label}</span></td>'
            f'<td class="mono">{port_str}</td>'
            f'<td class="mono">{cve_str}</td>'
            f'</tr>'
        )

    summary = (
        f"This report presents the results of a passive external "
        f"security assessment for {domain}. Public sources were used "
        f"to identify {len(subs)} subdomains and "
        f"{len(stats['unique_ips'])} unique IP addresses. "
        f"{stats['total_ports']} open ports were observed across the "
        f"discovered infrastructure, and {stats['total_cves']} known "
        f"CVEs were associated with these services. No active scanning "
        f"was performed."
    )

    recs = [
        "Review all internet-facing services and close any that are not required.",
        "Ensure remote access services (SSH, RDP) are protected with strong authentication.",
        "Verify that database services are not exposed to the public internet.",
        "Keep SSL/TLS certificates valid and monitor for upcoming expiry.",
        "Patch all systems associated with known CVEs identified in this report.",
        "Conduct periodic external exposure assessments to detect new risks.",
    ]
    rec_items = "".join(f"<li>{r}</li>" for r in recs)

    html = HTML_TEMPLATE.format(
        domain=domain,
        date=now,
        sub_count=len(subs),
        ip_count=len(stats["unique_ips"]),
        port_count=stats["total_ports"],
        cve_count=stats["total_cves"],
        summary=summary,
        high_count=stats["high"],
        review_count=stats["review"],
        info_count=stats["info"],
        sub_rows=sub_rows,
        ip_rows=ip_rows,
        rec_items=rec_items,
    )

    REPORTS_DIR.mkdir(exist_ok=True)
    safe_domain = domain.replace(".", "_")
    path = REPORTS_DIR / f"report_{safe_domain}.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path


# =========================================================
# Main
# =========================================================
def build_report(domain):
    subs, ips = load_data(domain)

    if not subs and not ips:
        print(f"No data found for domain: {domain}")
        return None, None

    stats = compute_stats(subs, ips)
    pdf_path = build_pdf(domain, subs, ips, stats)
    html_path = build_html(domain, subs, ips, stats)
    return pdf_path, html_path


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python report.py <domain>")
        print("Example: python report.py example.com")
        sys.exit(1)

    domain = sys.argv[1].lower().strip()
    print(f"\n=== Generating reports for {domain} ===\n")
    pdf, html = build_report(domain)
    if pdf and html:
        print(f"PDF  saved: {pdf}")
        print(f"HTML saved: {html}")
    else:
        print("No report generated.")