"""
Automated External Exposure & Attack Surface Monitoring Platform
PowerPoint Generator — FIXED VERSION
Prepared by: Nasir Naqvi
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

# ---------- Theme ----------
BG_DARK    = RGBColor(0x0B, 0x12, 0x20)
BG_CARD    = RGBColor(0x14, 0x1E, 0x33)
BLUE_DEEP  = RGBColor(0x1E, 0x3A, 0x8A)
BLUE_MID   = RGBColor(0x25, 0x63, 0xEB)
BLUE_LIGHT = RGBColor(0x60, 0xA5, 0xFA)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
GREY       = RGBColor(0xB0, 0xB8, 0xC5)
RED        = RGBColor(0xE5, 0x3E, 0x3E)
ORANGE     = RGBColor(0xF5, 0x9E, 0x0B)
GREEN      = RGBColor(0x22, 0xC5, 0x5E)

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def add_slide():
    slide = prs.slides.add_slide(BLANK)
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG_DARK
    bg.line.fill.background(); bg.shadow.inherit = False
    return slide


def add_text(slide, text, left, top, width, height,
             size=18, bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, font="Calibri"):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font
    return tb


def add_bullets(slide, items, left, top, width, height,
                size=16, color=WHITE, bullet_color=BLUE_LIGHT, spacing=Pt(12)):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = spacing
        r1 = p.add_run(); r1.text = "▪  "
        r1.font.color.rgb = bullet_color
        r1.font.size = Pt(size); r1.font.bold = True
        r2 = p.add_run(); r2.text = item
        r2.font.color.rgb = color
        r2.font.size = Pt(size); r2.font.name = "Calibri"
    return tb


def add_card(slide, left, top, width, height, fill=BG_CARD, line=None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid(); shape.fill.fore_color.rgb = fill
    if line:
        shape.line.color.rgb = line; shape.line.width = Pt(1.5)
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_arrow(slide, left, top, width, height, color=BLUE_LIGHT):
    a = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, left, top, width, height)
    a.fill.solid(); a.fill.fore_color.rgb = color
    a.line.fill.background(); a.shadow.inherit = False
    return a


def add_circle(slide, cx, cy, d, color):
    c = slide.shapes.add_shape(MSO_SHAPE.OVAL, cx - d // 2, cy - d // 2, d, d)
    c.fill.solid(); c.fill.fore_color.rgb = color
    c.line.fill.background(); c.shadow.inherit = False
    return c


def add_slide_title(slide, number, title):
    add_text(slide, f"{number:02d}", Inches(0.5), Inches(0.35),
             Inches(1.2), Inches(0.6), size=22, bold=True, color=BLUE_LIGHT)
    add_text(slide, title, Inches(1.7), Inches(0.35),
             Inches(11.0), Inches(0.7), size=22, bold=True, color=WHITE)


# ===== SLIDE 1 — Title =====
s = add_slide()
add_text(s, "AUTOMATED EXTERNAL EXPOSURE\n& ATTACK SURFACE MONITORING PLATFORM",
         Inches(0.8), Inches(2.2), Inches(11.7), Inches(1.8),
         size=36, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(s, "An Automated Security Reporting Tool",
         Inches(0.8), Inches(4.15), Inches(11.7), Inches(0.6),
         size=20, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)
add_text(s, "Prepared by: Nasir Naqvi",
         Inches(0.8), Inches(5.4), Inches(11.7), Inches(0.5),
         size=16, color=GREY, align=PP_ALIGN.CENTER)
add_text(s, "OPEN SOURCE — FREE TO DISTRIBUTE",
         Inches(0.8), Inches(6.5), Inches(11.7), Inches(0.5),
         size=12, bold=True, color=RED, align=PP_ALIGN.CENTER)


# ===== SLIDE 2 — The Challenge =====
s = add_slide()
add_slide_title(s, 2, "The Challenge")
add_bullets(s, [
    "Organizations lack full visibility into their external attack surface.",
    "Manual reconnaissance is slow, inconsistent, and expensive.",
    "New assets and exposures appear continuously.",
    "Clients demand continuous visibility, not one-time reports.",
], Inches(0.7), Inches(1.7), Inches(6.3), Inches(5.0), size=17)

add_card(s, Inches(7.4), Inches(1.6), Inches(5.4), Inches(5.2),
         fill=RGBColor(0x10, 0x18, 0x2C))
add_text(s, "CHAOS", Inches(7.7), Inches(1.85), Inches(2.2), Inches(0.5),
         size=16, bold=True, color=RED, align=PP_ALIGN.CENTER)
add_text(s, "ORDER", Inches(10.2), Inches(1.85), Inches(2.2), Inches(0.5),
         size=16, bold=True, color=GREEN, align=PP_ALIGN.CENTER)

for cx, cy in [(8.3, 3.1), (8.9, 4.1), (8.4, 5.1), (9.2, 5.9), (8.5, 2.4)]:
    add_circle(s, Inches(cx), Inches(cy), Inches(0.28), RED)
for cx, cy in [(10.6, 2.7), (11.3, 2.7), (10.6, 3.7),
               (11.3, 3.7), (10.6, 4.7), (11.3, 4.7)]:
    add_circle(s, Inches(cx), Inches(cy), Inches(0.28), GREEN)

ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                        Inches(9.5), Inches(3.95), Inches(0.7), Inches(0.4))
ar.fill.solid(); ar.fill.fore_color.rgb = BLUE_LIGHT
ar.line.fill.background(); ar.shadow.inherit = False

add_text(s, "CHAOS → ORDER",
         Inches(7.4), Inches(6.25), Inches(5.4), Inches(0.5),
         size=14, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)


# ===== SLIDE 3 — The Solution =====
s = add_slide()
add_slide_title(s, 3, "The Solution")
add_text(s, "A proprietary platform that automates external exposure "
            "discovery, correlation, and reporting.",
         Inches(0.7), Inches(1.4), Inches(12.0), Inches(0.7),
         size=15, color=GREY)

for i, t in enumerate(["Domains", "IP Addresses", "Certificates"]):
    add_card(s, Inches(0.7), Inches(2.5 + i * 1.15), Inches(2.6), Inches(0.9),
             fill=RGBColor(0x18, 0x24, 0x40), line=BLUE_DEEP)
    add_text(s, t, Inches(0.7), Inches(2.5 + i * 1.15), Inches(2.6), Inches(0.9),
             size=15, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)

add_arrow(s, Inches(3.5), Inches(3.75), Inches(0.7), Inches(0.45))
add_card(s, Inches(4.4), Inches(2.0), Inches(4.5), Inches(4.0),
         fill=RGBColor(0x11, 0x2A, 0x55), line=BLUE_MID)
add_text(s, "SECURITY\nINTELLIGENCE\nPLATFORM",
         Inches(4.4), Inches(3.35), Inches(4.5), Inches(1.6),
         size=22, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_arrow(s, Inches(9.1), Inches(3.75), Inches(0.7), Inches(0.45))

for i, t in enumerate(["Reports", "Alerts", "Dashboards"]):
    add_card(s, Inches(10.0), Inches(2.5 + i * 1.15), Inches(2.8), Inches(0.9),
             fill=RGBColor(0x0F, 0x2A, 0x1F), line=GREEN)
    add_text(s, t, Inches(10.0), Inches(2.5 + i * 1.15), Inches(2.8), Inches(0.9),
             size=15, bold=True, color=GREEN, align=PP_ALIGN.CENTER)

add_text(s, "Passive reconnaissance  •  Authorized data collection  •  "
            "Intelligent correlation",
         Inches(0.7), Inches(6.5), Inches(12.0), Inches(0.5),
         size=14, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)


# ===== SLIDE 4 — How It Works =====
s = add_slide()
add_slide_title(s, 4, "How It Works")
steps = ["Discover", "Enrich", "Analyze", "Report", "Monitor", "Alert"]
box_w, box_h = Inches(1.75), Inches(1.0)
start_x = Inches(0.55); gap = Inches(0.22)
arrow_w = Inches(0.35); y = Inches(2.7)
for i, step in enumerate(steps):
    x = start_x + i * (box_w + gap + arrow_w)
    shade = BLUE_DEEP if i % 2 == 0 else BLUE_MID
    add_card(s, x, y, box_w, box_h, fill=shade, line=BLUE_LIGHT)
    add_text(s, step, x, y, box_w, box_h,
             size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    if i < len(steps) - 1:
        add_arrow(s, x + box_w + Inches(0.01), y + Inches(0.3),
                  arrow_w, Inches(0.4))
add_text(s, "Passive-first, authorized-only methodology",
         Inches(0.7), Inches(4.6), Inches(12.0), Inches(0.5),
         size=16, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)
add_text(s, "Normalized asset database   •   Historical tracking   •   "
            "Change detection",
         Inches(0.7), Inches(5.2), Inches(12.0), Inches(0.5),
         size=15, color=GREY, align=PP_ALIGN.CENTER)


# ===== SLIDE 5 — Core Capabilities =====
s = add_slide()
add_slide_title(s, 5, "Core Capabilities — Current Version")
caps = [
    "Asset Discovery & Mapping", "Exposure Identification",
    "Analysis & Risk Observations",
    "Automated Reporting", "Continuous Monitoring", "Alerting & Notification",
    "Visualization", "Security & Authorization", "Basic Web Interface",
]
grid_left = Inches(0.6); grid_top = Inches(1.55)
cell_w = Inches(4.0); cell_h = Inches(1.55)
h_gap = Inches(0.2); v_gap = Inches(0.2)
for i, cap in enumerate(caps):
    r, c = divmod(i, 3)
    x = grid_left + c * (cell_w + h_gap)
    y = grid_top + r * (cell_h + v_gap)
    add_card(s, x, y, cell_w, cell_h, fill=BG_CARD,
             line=RGBColor(0x22, 0x2E, 0x4A))
    add_text(s, cap, x + Inches(0.3), y + Inches(0.45),
             cell_w - Inches(0.6), Inches(0.7),
             size=15, bold=True, color=WHITE, align=PP_ALIGN.LEFT)


# ===== SLIDE 6 — Asset Discovery =====
s = add_slide()
add_slide_title(s, 6, "Asset Discovery & Mapping")
add_bullets(s, [
    "Discovers subdomains, IPs, certificates, and relationships.",
    "Builds a normalized asset inventory.",
    "Tracks first-seen and last-seen timestamps.",
    "Maps domain-to-IP, IP-to-service, certificate-to-domain.",
], Inches(0.7), Inches(1.7), Inches(5.5), Inches(5.0), size=16)

def add_node(slide, cx, cy, label, color=BLUE_MID, d=Inches(1.1)):
    add_circle(slide, cx, cy, d, color)
    add_text(slide, label, cx - d // 2, cy - Inches(0.15), d, Inches(0.35),
             size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

cx_domain = Inches(10.2); cy_domain = Inches(2.3)
cx_ip     = Inches(9.1);  cy_ip     = Inches(3.7)
cx_cert   = Inches(11.3); cy_cert   = Inches(3.7)
cx_svc    = Inches(8.6);  cy_svc    = Inches(5.3)
cx_port   = Inches(9.6);  cy_port   = Inches(5.3)
cx_sub    = Inches(10.8); cy_sub    = Inches(5.3)
cx_tech   = Inches(11.8); cy_tech   = Inches(5.3)

for x1, y1, x2, y2 in [
    (cx_domain, cy_domain, cx_ip, cy_ip),
    (cx_domain, cy_domain, cx_cert, cy_cert),
    (cx_ip, cy_ip, cx_svc, cy_svc),
    (cx_ip, cy_ip, cx_port, cy_port),
    (cx_cert, cy_cert, cx_sub, cy_sub),
    (cx_cert, cy_cert, cx_tech, cy_tech),
]:
    ln = s.shapes.add_connector(1, x1, y1, x2, y2)
    ln.line.color.rgb = BLUE_LIGHT
    ln.line.width = Pt(1.75)

add_node(s, cx_domain, cy_domain, "DOMAIN", BLUE_DEEP, Inches(1.4))
add_node(s, cx_ip, cy_ip, "IP", BLUE_MID)
add_node(s, cx_cert, cy_cert, "CERT", BLUE_MID)
add_node(s, cx_svc, cy_svc, "SERVICE", BLUE_LIGHT)
add_node(s, cx_port, cy_port, "PORT", BLUE_LIGHT)
add_node(s, cx_sub, cy_sub, "SUBDOMAIN", BLUE_LIGHT)
add_node(s, cx_tech, cy_tech, "TECH", BLUE_LIGHT)


# ===== SLIDE 7 — Exposure Identification =====
s = add_slide()
add_slide_title(s, 7, "Exposure Identification")
add_bullets(s, [
    "Identifies open ports, running services, and technology fingerprints.",
    "Detects known vulnerabilities and expired certificates.",
    "Classifies services by risk level.",
    "Flags unexpected or non-standard open ports.",
], Inches(0.7), Inches(1.7), Inches(5.5), Inches(5.0), size=16)

matrix_left = Inches(6.8); matrix_top = Inches(1.9)
cell = Inches(0.72); gap = Inches(0.08)
colors = [
    [GREEN, GREEN, BLUE_MID, ORANGE],
    [GREEN, BLUE_MID, ORANGE, RED],
    [BLUE_MID, ORANGE, RED, RED],
    [ORANGE, RED, RED, RED],
]
for r in range(4):
    for c in range(4):
        x = matrix_left + c * (cell + gap)
        y = matrix_top + r * (cell + gap)
        box = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, cell, cell)
        box.fill.solid(); box.fill.fore_color.rgb = colors[r][c]
        box.line.fill.background(); box.shadow.inherit = False

legend_y = matrix_top + 4 * (cell + gap) + Inches(0.2)
for i, (label, col) in enumerate([("Low", GREEN), ("Review", BLUE_MID),
                                  ("Attention", ORANGE), ("High", RED)]):
    x = matrix_left + i * Inches(1.15)
    add_text(s, label, x, legend_y, Inches(1.1), Inches(0.4),
             size=13, bold=True, color=col, align=PP_ALIGN.CENTER)
add_text(s, "SERVICE / PORT RISK MATRIX",
         matrix_left, legend_y + Inches(0.6), Inches(4.7), Inches(0.4),
         size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)


# ===== SLIDE 8 — Risk & Reporting =====
s = add_slide()
add_slide_title(s, 8, "Risk & Reporting")
add_bullets(s, [
    "Automated risk scoring for assets and domains.",
    "Priority tiers: High Attention, Review, Informational.",
    "Professional PDF reports with executive summary and recommendations.",
    "Export formats: PDF, CSV, JSON, GraphML.",
], Inches(0.7), Inches(1.7), Inches(5.8), Inches(5.0), size=16)

rm_left = Inches(6.8); rm_top = Inches(1.7)
rm_w = Inches(5.6);   rm_h = Inches(5.2)
add_card(s, rm_left, rm_top, rm_w, rm_h,
         fill=RGBColor(0x10, 0x18, 0x2C), line=BLUE_DEEP)
add_text(s, "EXTERNAL SECURITY ASSESSMENT",
         rm_left, rm_top + Inches(0.3), rm_w, Inches(0.5),
         size=15, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
for i, (label, col) in enumerate([("HIGH ATTENTION", RED),
                                  ("REVIEW", ORANGE),
                                  ("INFORMATIONAL", GREEN)]):
    y = rm_top + Inches(1.15 + i * 1.15)
    add_card(s, rm_left + Inches(0.4), y, rm_w - Inches(0.8),
             Inches(0.8), fill=col)
    add_text(s, label, rm_left + Inches(0.4), y,
             rm_w - Inches(0.8), Inches(0.8),
             size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(s, "Executive Summary  •  Findings  •  Recommendations",
         rm_left, rm_top + rm_h - Inches(0.65), rm_w, Inches(0.5),
         size=12, color=GREY, align=PP_ALIGN.CENTER)


# ===== SLIDE 9 — Continuous Monitoring =====
s = add_slide()
add_slide_title(s, 9, "Continuous Monitoring & Change Detection")
add_bullets(s, [
    "Scheduled daily, weekly, or custom scans.",
    "Historical snapshots stored securely.",
    "Detects new subdomains, IPs, ports, services, and certificate changes.",
    "\"What Changed\" summaries highlight new exposures.",
], Inches(0.7), Inches(1.7), Inches(6.0), Inches(5.0), size=16)

tl_left = Inches(7.4); tl_top = Inches(1.7)
tl_w = Inches(5.2);   tl_h = Inches(5.0)
add_card(s, tl_left, tl_top, tl_w, tl_h,
         fill=RGBColor(0x10, 0x18, 0x2C), line=BLUE_DEEP)
add_text(s, "WHAT CHANGED", tl_left, tl_top + Inches(0.3),
         tl_w, Inches(0.5),
         size=18, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)
for i, (day, msg) in enumerate([("MON", "Baseline"), ("WED", "+2 assets"),
                                ("FRI", "+1 service"),
                                ("SUN", "Certificate changed")]):
    y = tl_top + Inches(1.35 + i * 0.85)
    add_text(s, day, tl_left + Inches(0.4), y, Inches(0.9), Inches(0.4),
             size=14, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.LEFT)
    line = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                              tl_left + Inches(1.3), y + Inches(0.18),
                              Inches(1.5), Pt(1.5))
    line.fill.solid(); line.fill.fore_color.rgb = BLUE_LIGHT
    line.line.fill.background(); line.shadow.inherit = False
    add_text(s, msg, tl_left + Inches(3.0), y,
             tl_w - Inches(3.2), Inches(0.4),
             size=13, color=WHITE, align=PP_ALIGN.LEFT)


# ===== SLIDE 10 — Advanced Capabilities =====
s = add_slide()
add_slide_title(s, 10, "Advanced Capabilities — Post-Upgrade Roadmap")
items = [
    "Expanded Intelligence Sources", "AI-Powered Analysis",
    "Advanced Threat Detection", "Real-Time & Distributed Monitoring",
    "Multi-Tenant SaaS Platform", "Compliance & Governance",
    "Advanced Reporting & Analytics", "Automation & Orchestration",
    "Advanced Graph & Investigation Workspace",
    "Commercial & Operational Features",
]
col_left = Inches(0.7); col_right = Inches(6.9)
top = Inches(1.6); row_h = Inches(0.95)
for i, item in enumerate(items):
    col = col_left if i < 5 else col_right
    row = i if i < 5 else i - 5
    y = top + row * row_h
    add_card(s, col, y, Inches(5.8), Inches(0.8),
             fill=BG_CARD, line=RGBColor(0x22, 0x2E, 0x4A))
    add_text(s, f"{i+1:02d}", col + Inches(0.25), y + Inches(0.18),
             Inches(0.7), Inches(0.5),
             size=16, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.LEFT)
    add_text(s, item, col + Inches(1.0), y + Inches(0.15),
             Inches(4.6), Inches(0.6),
             size=14, bold=True, color=WHITE, align=PP_ALIGN.LEFT)


# ===== SLIDE 11 — Deployment & Integration =====
s = add_slide()
add_slide_title(s, 11, "Deployment & Integration Options")
opts = [("SERVER", "Self-Hosted"), ("CLOUD", "Cloud-Hosted SaaS"),
        ("BRAND", "White-Label"), ("API", "API Access")]
card_w = Inches(2.9); card_h = Inches(4.3)
gap = Inches(0.35); start = Inches(0.7); top = Inches(1.8)
for i, (head, sub) in enumerate(opts):
    x = start + i * (card_w + gap)
    add_card(s, x, top, card_w, card_h, fill=BG_CARD,
             line=RGBColor(0x22, 0x2E, 0x4A))
    add_text(s, head, x, top + Inches(0.9), card_w, Inches(0.5),
             size=20, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)
    add_text(s, sub, x + Inches(0.15), top + Inches(2.6),
             card_w - Inches(0.3), Inches(0.6),
             size=15, bold=True, color=WHITE, align=PP_ALIGN.CENTER)


# ===== SLIDE 12 — Business Value =====
s = add_slide()
add_slide_title(s, 12, "Business Value")
vals = [
    ("Time Savings",        "Automates hours of manual work."),
    ("Recurring Revenue",   "Enables subscription-based monitoring."),
    ("Service Enhancement", "Adds continuous attack-surface monitoring."),
    ("Scalability",         "Serves multiple clients from one platform."),
    ("Competitive Edge",    "Enterprise-grade capabilities for all clients."),
]
top = Inches(1.55); row_h = Inches(0.95)
for i, (head, sub) in enumerate(vals):
    y = top + i * row_h
    add_card(s, Inches(0.7), y, Inches(11.9), Inches(0.82),
             fill=BG_CARD, line=RGBColor(0x22, 0x2E, 0x4A))
    add_text(s, head, Inches(1.0), y + Inches(0.18),
             Inches(3.5), Inches(0.5),
             size=15, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.LEFT)
    add_text(s, sub, Inches(4.6), y + Inches(0.18),
             Inches(7.8), Inches(0.5),
             size=15, color=WHITE, align=PP_ALIGN.LEFT)


# ===== SLIDE 13 — Proposed Next Steps =====
s = add_slide()
add_slide_title(s, 13, "Proposed Next Steps")
add_text(s, "A structured path from confidential review to commercial launch.",
         Inches(0.7), Inches(1.2), Inches(12.0), Inches(0.5),
         size=14, color=GREY)
stair_steps = [
    ("1", "Confidential Review"),
    ("2", "Pilot Program"),
    ("3", "Validation"),
    ("4", "Partnership Discussion"),
    ("5", "Commercial Launch"),
]
box_w = Inches(2.6); box_h = Inches(0.85)
base_x = Inches(0.5); base_y = Inches(6.2)
step_x = Inches(2.35); step_y = Inches(0.95)
for i, (num, label) in enumerate(stair_steps):
    x = base_x + i * step_x
    y = base_y - i * step_y
    add_card(s, x, y, box_w, box_h, fill=BLUE_MID, line=BLUE_LIGHT)
    add_text(s, num, x + Inches(0.15), y + Inches(0.18),
             Inches(0.5), Inches(0.5),
             size=14, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    add_text(s, label, x + Inches(0.7), y + Inches(0.18),
             box_w - Inches(0.8), Inches(0.5),
             size=14, bold=True, color=WHITE, align=PP_ALIGN.LEFT)


# ===== SLIDE 14 — Closing =====
s = add_slide()
add_text(s, "CONFIDENTIAL",
         Inches(0.8), Inches(1.8), Inches(11.7), Inches(0.5),
         size=14, bold=True, color=RED, align=PP_ALIGN.CENTER)
add_text(s, "PROPRIETARY SECURITY INTELLIGENCE",
         Inches(0.8), Inches(2.4), Inches(11.7), Inches(0.7),
         size=26, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.CENTER)
add_text(s, "Automated External Exposure &\nAttack Surface Monitoring Platform",
         Inches(0.8), Inches(3.35), Inches(11.7), Inches(1.3),
         size=22, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(s, "Prepared by: Nasir Naqvi",
         Inches(0.8), Inches(5.3), Inches(11.7), Inches(0.5),
         size=16, color=GREY, align=PP_ALIGN.CENTER)
add_text(s, "Contact: [Your Email / Phone]",
         Inches(0.8), Inches(5.85), Inches(11.7), Inches(0.5),
         size=14, color=GREY, align=PP_ALIGN.CENTER)


# ---------- Save ----------
prs.save("Automated_External_Exposure_Deck_FIXED.pptx")
print("Deck created: Automated_External_Exposure_Deck_FIXED.pptx")