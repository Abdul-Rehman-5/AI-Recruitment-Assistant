from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from io import BytesIO
from xml.sax.saxutils import escape


# ── Color Palette ──
DARK       = colors.HexColor("#0a0d14")
BLUE       = colors.HexColor("#3b82f6")
PURPLE     = colors.HexColor("#8b5cf6")
TEAL       = colors.HexColor("#14b8a6")
AMBER      = colors.HexColor("#f59e0b")
GREEN      = colors.HexColor("#10b981")
RED        = colors.HexColor("#ef4444")
LIGHT_GRAY = colors.HexColor("#94a3b8")
MID_GRAY   = colors.HexColor("#334155")
WHITE      = colors.white
BG_CARD    = colors.HexColor("#0d1117")
BORDER     = colors.HexColor("#1e2433")


def _styles():
    base = getSampleStyleSheet()

    return {
        "name": ParagraphStyle(
            "name",
            fontSize=22,
            fontName="Helvetica-Bold",
            textColor=WHITE,
            leading=28,
        ),
        "role": ParagraphStyle(
            "role",
            fontSize=11,
            fontName="Helvetica",
            textColor=LIGHT_GRAY,
            leading=16,
        ),
        "section_title": ParagraphStyle(
            "section_title",
            fontSize=9,
            fontName="Helvetica-Bold",
            textColor=BLUE,
            leading=14,
            spaceBefore=4,
            spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "body",
            fontSize=10,
            fontName="Helvetica",
            textColor=LIGHT_GRAY,
            leading=15,
            spaceAfter=4,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            fontSize=10,
            fontName="Helvetica",
            textColor=LIGHT_GRAY,
            leading=15,
            leftIndent=12,
            spaceAfter=3,
        ),
        "q_label": ParagraphStyle(
            "q_label",
            fontSize=8,
            fontName="Helvetica-Bold",
            textColor=BLUE,
            leading=12,
        ),
        "q_text": ParagraphStyle(
            "q_text",
            fontSize=10,
            fontName="Helvetica",
            textColor=LIGHT_GRAY,
            leading=14,
            spaceAfter=6,
        ),
        "assessment": ParagraphStyle(
            "assessment",
            fontSize=10,
            fontName="Helvetica",
            textColor=colors.HexColor("#c4b5fd"),
            leading=15,
        ),
        "tag_green": ParagraphStyle(
            "tag_green",
            fontSize=9,
            fontName="Helvetica-Bold",
            textColor=GREEN,
        ),
        "tag_red": ParagraphStyle(
            "tag_red",
            fontSize=9,
            fontName="Helvetica-Bold",
            textColor=RED,
        ),
    }


def _section_header(title: str, s):
    return [
        Spacer(1, 5 * mm),
        Paragraph(title.upper(), s["section_title"]),
        HRFlowable(
            width="100%",
            thickness=0.5,
            color=MID_GRAY,
            spaceAfter=4
        ),
    ]


def _score_table(semantic, skill, final):
    def bar_color(v):
        if v >= 75: return GREEN
        if v >= 50: return AMBER
        return RED

    data = [
        ["METRIC", "SCORE", "RATING"],
        ["Semantic Match",  f"{semantic}%", ""],
        ["Skill Match",     f"{skill}%",    ""],
        ["Final ATS Score", f"{final}%",    ""],
    ]

    col_widths = [90 * mm, 30 * mm, 50 * mm]

    style = TableStyle([
        # Header row
        ("BACKGROUND",   (0, 0), (-1, 0), MID_GRAY),
        ("TEXTCOLOR",    (0, 0), (-1, 0), LIGHT_GRAY),
        ("FONTNAME",     (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE",     (0, 0), (-1, 0), 8),
        ("TOPPADDING",   (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING",(0, 0), (-1, 0), 6),
        # Data rows
        ("BACKGROUND",   (0, 1), (-1, -1), BG_CARD),
        ("TEXTCOLOR",    (0, 1), (0, -1),  WHITE),
        ("TEXTCOLOR",    (1, 1), (1, -1),  WHITE),
        ("FONTNAME",     (1, 1), (1, -1),  "Helvetica-Bold"),
        ("FONTSIZE",     (0, 1), (-1, -1), 10),
        ("TOPPADDING",   (0, 1), (-1, -1), 7),
        ("BOTTOMPADDING",(0, 1), (-1, -1), 7),
        ("LEFTPADDING",  (0, 0), (-1, -1), 10),
        # Grid
        ("GRID",         (0, 0), (-1, -1), 0.4, BORDER),
        ("ROWBACKGROUNDS",(0,1),(-1,-1), [BG_CARD, colors.HexColor("#111827")]),
        # Score colors
        ("TEXTCOLOR", (1, 1), (1, 1), bar_color(semantic)),
        ("TEXTCOLOR", (1, 2), (1, 2), bar_color(skill)),
        ("TEXTCOLOR", (1, 3), (1, 3), bar_color(final)),
    ])

    tbl = Table(data, colWidths=col_widths)
    tbl.setStyle(style)
    return tbl


def _text(value, style):
    # Paragraph reads tags such as <img src=...>, and this text comes from a resume or the AI model
    return Paragraph(escape(str(value)), style)


def generate_pdf_report(candidate: dict) -> bytes:
    buffer = BytesIO()
    s = _styles()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
    )

    story = []

    # ══ HEADER BANNER ══
    header_data = [[
        _text(candidate.get("candidate_name", "Unknown"), s["name"]),
        Paragraph("AI Recruitment Report", s["role"]),
    ]]
    header_tbl = Table(
        header_data,
        colWidths=[110 * mm, 60 * mm]
    )
    header_tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), DARK),
        ("TOPPADDING",    (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING",   (0, 0), (-1, -1), 12),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 12),
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN",         (1, 0), (1, 0),   "RIGHT"),
        ("LINEBELOW",     (0, 0), (-1, -1), 2, BLUE),
    ]))
    story.append(header_tbl)
    story.append(Spacer(1, 6 * mm))

    # ══ CONTACT INFO ══
    story += _section_header("Contact Information", s)

    contact_data = [
        ["Name",  candidate.get("candidate_name", "—"),
         "Email", candidate.get("email", "—")],
        ["Phone", candidate.get("phone", "—"),
         "File",  candidate.get("filename", "—")],
    ]
    contact_tbl = Table(
        contact_data,
        colWidths=[20*mm, 75*mm, 20*mm, 55*mm]
    )
    contact_tbl.setStyle(TableStyle([
        ("FONTNAME",     (0, 0), (-1, -1), "Helvetica"),
        ("FONTNAME",     (0, 0), (0, -1),  "Helvetica-Bold"),
        ("FONTNAME",     (2, 0), (2, -1),  "Helvetica-Bold"),
        ("FONTSIZE",     (0, 0), (-1, -1), 9),
        ("TEXTCOLOR",    (0, 0), (-1, -1), LIGHT_GRAY),
        ("TEXTCOLOR",    (0, 0), (0, -1),  WHITE),
        ("TEXTCOLOR",    (2, 0), (2, -1),  WHITE),
        ("TOPPADDING",   (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 4),
        ("BACKGROUND",   (0, 0), (-1, -1), BG_CARD),
        ("GRID",         (0, 0), (-1, -1), 0.4, BORDER),
    ]))
    story.append(contact_tbl)

    # ══ SCORES ══
    story += _section_header("ATS Score Breakdown", s)
    story.append(_score_table(
        candidate.get("semantic_score", 0),
        candidate.get("skill_score", 0),
        candidate.get("final_score", 0),
    ))

    # ══ SKILLS ══
    story += _section_header("Skill Analysis", s)

    matched = candidate.get("matched_skills", [])
    missing = candidate.get("missing_skills", [])

    skills_data = [
        [
            Paragraph("✓  MATCHED SKILLS", s["tag_green"]),
            Paragraph("✗  MISSING SKILLS", s["tag_red"]),
        ],
        [
            _text(
                "  ·  ".join(matched) if matched else "None identified",
                s["body"]
            ),
            _text(
                "  ·  ".join(missing) if missing else "No gaps found",
                s["body"]
            ),
        ]
    ]
    skills_tbl = Table(
        skills_data,
        colWidths=[85 * mm, 85 * mm]
    )
    skills_tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), BG_CARD),
        ("TOPPADDING",    (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING",   (0, 0), (-1, -1), 10),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 10),
        ("VALIGN",        (0, 0), (-1, -1), "TOP"),
        ("GRID",          (0, 0), (-1, -1), 0.4, BORDER),
    ]))
    story.append(skills_tbl)

    # ══ AI ANALYSIS ══
    analysis = candidate.get("ai_analysis", {})

    story += _section_header("Strengths", s)
    for item in analysis.get("strengths", []):
        story.append(_text(f"•  {item}", s["bullet"]))

    story += _section_header("Areas to Probe", s)
    for item in analysis.get("weaknesses", []):
        story.append(_text(f"•  {item}", s["bullet"]))

    story += _section_header("Recommendations", s)
    for item in analysis.get("recommendations", []):
        story.append(_text(f"•  {item}", s["bullet"]))

    story += _section_header("Hiring Assessment", s)
    story.append(_text(
        analysis.get("hiring_assessment", "—"),
        s["assessment"]
    ))

    # ══ INTERVIEW QUESTIONS ══
    questions = candidate.get("interview_questions", {})

    categories = [
        ("Technical Questions",  "technical",  "🔧"),
        ("Project Questions",    "project",    "📁"),
        ("Behavioral Questions", "behavioral", "🧠"),
    ]

    for title, key, emoji in categories:
        qs = questions.get(key, [])
        if not qs:
            continue

        story += _section_header(f"{emoji}  {title}", s)

        for idx, q in enumerate(qs, start=1):
            story.append(Paragraph(f"Q{idx}", s["q_label"]))
            story.append(_text(q, s["q_text"]))

    # ══ FOOTER NOTE ══
    story.append(Spacer(1, 8 * mm))
    story.append(HRFlowable(
        width="100%",
        thickness=0.5,
        color=MID_GRAY
    ))
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph(
        "Generated by RecruitIQ · AI-Powered Candidate Screening Platform",
        ParagraphStyle(
            "footer",
            fontSize=8,
            fontName="Helvetica",
            textColor=MID_GRAY,
            alignment=TA_CENTER,
        )
    ))

    doc.build(story)
    return buffer.getvalue()