import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# -------------------------------------------------------------
# PALETTE & DESIGN SYSTEM: Executive Obsidian & Electric Cyan
# -------------------------------------------------------------
BG_COLOR       = RGBColor(11, 15, 25)      # #0B0F19 Deep Obsidian
PANEL_BG       = RGBColor(19, 27, 46)     # #131B2E Card Surface
PANEL_BG_ALT   = RGBColor(26, 36, 61)     # #1A243D Highlight Card
PANEL_BORDER   = RGBColor(36, 48, 72)     # #243048 Subtle Wireframe Border
ACCENT_BLUE    = RGBColor(37, 99, 235)    # #2563EB Cobalt Blue
ACCENT_CYAN    = RGBColor(6, 182, 212)    # #06B6D4 Electric Cyan
ACCENT_AMBER   = RGBColor(245, 158, 11)   # #F59E0B Sandalwood / Amber
ACCENT_GREEN   = RGBColor(16, 185, 129)   # #10B981 Mint Success
TEXT_WHITE     = RGBColor(248, 250, 252)  # #F8FAFC Pure Chalk
TEXT_MUTED     = RGBColor(148, 163, 184)  # #94A3B8 Slate Gray
TEXT_DIM       = RGBColor(100, 116, 139)  # #64748B Dim Text

FONT_HEADLINE = "Trebuchet MS"
FONT_BODY     = "Segoe UI"
FONT_MONO     = "Consolas"

def create_investor_ready_pitch(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def set_slide_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.color.rgb = BG_COLOR
        return bg

    def add_header(slide, slide_num, total_slides, section_tag, title, subtitle=None):
        # Section Tag
        top_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(9.5), Inches(0.35))
        tf = top_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = f"GEETORUSAI // INVESTOR PITCH // {section_tag.upper()}"
        p.font.name = FONT_MONO
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN

        # Slide Number
        num_box = slide.shapes.add_textbox(Inches(10.5), Inches(0.4), Inches(2.0), Inches(0.35))
        tf_num = num_box.text_frame
        tf_num.margin_left = tf_num.margin_top = tf_num.margin_right = tf_num.margin_bottom = 0
        p_num = tf_num.paragraphs[0]
        p_num.alignment = PP_ALIGN.RIGHT
        p_num.text = f"[ {slide_num:02d} / {total_slides:02d} ]"
        p_num.font.name = FONT_MONO
        p_num.font.size = Pt(10)
        p_num.font.color.rgb = TEXT_MUTED

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.55))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title
        p_t.font.name = FONT_HEADLINE
        p_t.font.size = Pt(21)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_WHITE

        if subtitle:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.7), Inches(0.35))
            tf_s = sub_box.text_frame
            tf_s.word_wrap = True
            tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
            p_s = tf_s.paragraphs[0]
            p_s.text = subtitle
            p_s.font.name = FONT_BODY
            p_s.font.size = Pt(11.5)
            p_s.font.color.rgb = TEXT_MUTED

    def add_card(slide, left, top, width, height, title=None, bg_color=PANEL_BG, border_color=PANEL_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if title:
            tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(0.35))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title.upper()
            p.font.name = FONT_MONO
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN
        return card

    def add_metric_callout(slide, left, top, width, height, number, label, subtext=None, num_color=ACCENT_CYAN):
        add_card(slide, left, top, width, height)
        tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(height - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = number
        p0.font.name = FONT_HEADLINE
        p0.font.size = Pt(28)
        p0.font.bold = True
        p0.font.color.rgb = num_color

        p1 = tf.add_paragraph()
        p1.text = label
        p1.font.name = FONT_BODY
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_WHITE
        p1.space_before = Pt(4)

        if subtext:
            p2 = tf.add_paragraph()
            p2.text = subtext
            p2.font.name = FONT_BODY
            p2.font.size = Pt(9.5)
            p2.font.color.rgb = TEXT_MUTED
            p2.space_before = Pt(2)

    def set_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    TOTAL_SLIDES = 15

    # =========================================================================
    # SLIDE 01: TITLE & HERO VALUE PROPOSITION
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1)
    
    add_card(s1, 0.8, 1.2, 11.733, 5.5, bg_color=PANEL_BG, border_color=ACCENT_BLUE)
    tb_t = s1.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(10.9), Inches(4.8))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True

    p = tf_t.paragraphs[0]
    p.text = "GEETORUSAI // INVESTOR PRESENTATION // SEED ROUND 2026"
    p.font.name = FONT_MONO
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p1 = tf_t.add_paragraph()
    p1.text = "The Sovereign AI Agent Control Plane"
    p1.font.name = FONT_HEADLINE
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.space_before = Pt(8)

    p1_sub = tf_t.add_paragraph()
    p1_sub.text = "& Virtual Company Operating System"
    p1_sub.font.name = FONT_HEADLINE
    p1_sub.font.size = Pt(30)
    p1_sub.font.bold = True
    p1_sub.font.color.rgb = ACCENT_AMBER
    p1_sub.space_before = Pt(2)

    p2 = tf_t.add_paragraph()
    p2.text = "Deploy governed, multi-agent engineering organizations with 70%+ token cost savings,\nverifiable crash recovery, zero vendor lock-in, and instant zero-DevOps deployment."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(13.5)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(14)

    p3 = tf_t.add_paragraph()
    p3.text = (
        "• Target Financing Ask: $1,500,000 USD Seed Round (15.0% Equity at $10.0M Post-Money Valuation)\n"
        "• Verified Codebase Scale: 16 Production Subsystems | 137 Relational Tables | 2,179 Automated Tests\n"
        "• Technical Leadership: Udhaya Kumar & Core Engineering Contributor Network | Tamil Nadu, India\n"
        "• Current Status: Verified Release Candidate 1 (RC-1) for Self-Hosted & Sovereign Enterprise Deployments"
    )
    p3.font.name = FONT_MONO
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = TEXT_WHITE
    p3.space_before = Pt(20)

    set_speaker_notes(s1, "Good morning, investors. I am Udhaya Kumar, founder of GeetorusAI. Over the past two years, the industry witnessed an explosion of generative AI models and single-developer coding assistants like Cursor and Claude Code. But in real-world software engineering, single-agent chatbots don't build scalable products—coordinated teams do. GeetorusAI is the world's first sovereign AI agent control plane and virtual company operating system. We allow engineering leaders to deploy coordinated departments of autonomous agents—Tech Leads, Coders, and QA—governed by daily budget hard-stops, human approval gates, and verifiable crash recovery. We are raising a $1.5 Million Seed round for 15% equity at an implied $10 Million post-money valuation, backed by 16 production subsystems, 137 PostgreSQL relational tables, and over 2,100 passing automated tests.")

    # =========================================================================
    # SLIDE 02: THE MARKET CRISIS (THE PROBLEM)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2)
    add_header(s2, 2, TOTAL_SLIDES, "THE MARKET CRISIS",
               "The Three Fatal Barriers to Enterprise AI Agent Adoption",
               "Why 40%+ of enterprise agent initiatives risk cancellation in 2026 without centralized governance (Gartner).")

    col_w = 3.75
    gap = 0.24
    problems = [
        ("01 // RUNAWAY TOKEN BLEED",
         "$500-$2,000 / Mo / Dev",
         "Autonomous agent loops cycle blindly on compiler errors and bloated contexts, consuming expensive frontier model tokens (Claude 3.5 Sonnet / GPT-4o) without financial budget caps.",
         RGBColor(239, 68, 68)),
        ("02 // ROGUE UNVERIFIED EXECUTION",
         "Destructive Command Risk",
         "Agents execute arbitrary shell commands, modify production git branches without authorization, and hallucinate regressions with zero human-in-the-loop approval gates.",
         ACCENT_AMBER),
        ("03 // UNGOVERNED AGENT SPRAWL",
         "Siloed Chat Sessions",
         "Developers run isolated terminal bots. No shared company memory, no org chart hierarchy, no financial budget hard-stops, and high vendor lock-in to proprietary cloud APIs.",
         ACCENT_CYAN)
    ]
    for idx, (tag, stat, desc, col) in enumerate(problems):
        x = 0.8 + idx * (col_w + gap)
        add_card(s2, x, 1.8, col_w, 5.0)
        tb = s2.shapes.add_textbox(Inches(x + 0.25), Inches(2.0), Inches(col_w - 0.5), Inches(4.5))
        tf = tb.text_frame
        tf.word_wrap = True

        p_tag = tf.paragraphs[0]
        p_tag.text = tag
        p_tag.font.name = FONT_MONO
        p_tag.font.size = Pt(10)
        p_tag.font.bold = True
        p_tag.font.color.rgb = col

        p_stat = tf.add_paragraph()
        p_stat.text = stat
        p_stat.font.name = FONT_HEADLINE
        p_stat.font.size = Pt(20)
        p_stat.font.bold = True
        p_stat.font.color.rgb = TEXT_WHITE
        p_stat.space_before = Pt(8)

        p_desc = tf.add_paragraph()
        p_desc.text = desc
        p_desc.font.name = FONT_BODY
        p_desc.font.size = Pt(11)
        p_desc.font.color.rgb = TEXT_MUTED
        p_desc.space_before = Pt(10)

    set_speaker_notes(s2, "When engineering organizations attempt to transition from simple chat assistants to long-running autonomous agent workflows, they immediately hit three critical barriers that cause over 40% of enterprise agent initiatives to fail or get cancelled. First, runaway token bleeding: developers routinely incur $500 to $2,000 per month in unexpected frontier model bills. Second, rogue unverified execution: agents execute arbitrary shell commands and push unreviewed code directly to git repositories without security sign-offs. And third, ungoverned agent sprawl with zero shared context or reporting lines. GeetorusAI was engineered specifically to solve this triple crisis.")

    # =========================================================================
    # SLIDE 03: THE GEETORUSAI SOLUTION
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3)
    add_header(s3, 3, TOTAL_SLIDES, "THE SOLUTION",
               "The Virtual Company Operating System: Governed Multi-Agent Fleets",
               "Transforming chaotic AI scripts into predictable, auditable corporate engineering departments.")

    add_card(s3, 0.8, 1.8, 5.7, 5.0, title="THE VIRTUAL COMPANY PARADIGM")
    tb_sol = s3.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf_sol = tb_sol.text_frame
    tf_sol.word_wrap = True

    sol_bullets = [
        ("Hierarchical Org Charts:", "Agents report to Tech Leads and Architects; tasks decompose into structured DAG issues with clear accountability."),
        ("Human-in-the-Loop (HITL) Gates:", "Destructive shell commands and code merges are trapped in an Amber state requiring board sign-off."),
        ("Financial Hard-Stops:", "Strict daily and monthly budget caps in cents per company, agent, and issue prevent runaway billing."),
        ("Sovereign Local-First:", "Zero data exfiltration. Operates air-gapped on local Ollama / vLLM models or connects to 14 cloud providers.")
    ]
    for idx, (t, d) in enumerate(sol_bullets):
        p = tf_sol.paragraphs[0] if idx == 0 else tf_sol.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(10)
        
        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(10.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    add_card(s3, 6.7, 1.8, 5.833, 5.0, title="RUNNING PLATFORM INTERFACE")
    img_path = "c:/Users/mohamed farhan/testing-marketing/docs/pitch/geetorus_dashboard.png"
    if os.path.exists(img_path):
        s3.shapes.add_picture(img_path, Inches(6.9), Inches(2.3), Inches(5.433), Inches(4.3))
    else:
        tb_ph = s3.shapes.add_textbox(Inches(7.0), Inches(2.5), Inches(5.2), Inches(3.5))
        tf_ph = tb_ph.text_frame
        p = tf_ph.paragraphs[0]
        p.text = "[ LIVE DASHBOARD ON PORT 3100 ]"
        p.font.name = FONT_MONO
        p.font.size = Pt(14)
        p.font.color.rgb = ACCENT_CYAN

    set_speaker_notes(s3, "Our solution is the Virtual Company Operating System. Rather than treating an LLM as an interactive chatbot, GeetorusAI models work as a real, governed corporate engineering department. On the right, you are looking at our running platform on port 3100. Tech Leads decompose strategic goals into structured task trees; specialized developer agents draft code inside isolated Git worktrees; and QA agents run verification test suites. Crucially, whenever an agent attempts a sensitive shell command or production code merge, Geetorus halts the action in an Amber approval state, alerting human operators via real-time WebSockets or team chat.")

    # =========================================================================
    # SLIDE 04: CORE TECHNOLOGICAL BREAKTHROUGHS
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4)
    add_header(s4, 4, TOTAL_SLIDES, "CORE INNOVATIONS",
               "Four Unfair Architectural Moats Competitors Cannot Easily Replicate",
               "Deep systems engineering: compiler AST verification, Rust supervisors, and embedded databases.")

    innovations = [
        ("01 // SPECULATIVE FAST-DRAFT ENGINE",
         "70%+ Token Cost Reduction",
         "Dual-model pipeline: Generates candidate diffs locally via Ollama (qwen2.5-coder:7b) at $0 cost; uses frontier models (Claude 3.5 Sonnet) ONLY for compact verification diffs. Empirically verified across 16/16 tests.",
         ACCENT_GREEN),
        ("02 // PONYTAIL ANTI-OVERENGINEERING",
         "Strict YAGNI Decision Ladder",
         "Forces agents through a 5-step engineering filter (YAGNI -> Audit Existing -> Native First -> Direct Expression -> Minimal Code). Automatically rejects diffs that add bloated abstractions.",
         ACCENT_CYAN),
        ("03 // RUST SUPERVISOR & OUTBOX",
         "Durable Crash Recovery",
         "Mode 0600 private atomic outbox with HMAC-SHA-256 authenticated ACKs. If an agent process crashes or the network drops, tasks resume without corrupting git repositories.",
         ACCENT_AMBER),
        ("04 // ZERO-DEVOPS EMBEDDED DB",
         "< 3-Minute Time-to-Value",
         "Bundled embedded PostgreSQL engine automatically executes 422 migrations on 'pnpm dev'. Zero Docker daemon or external database setup required for developer evaluation.",
         ACCENT_BLUE)
    ]
    card_w = 5.75
    card_h = 2.35
    for idx, (tag, stat, desc, col) in enumerate(innovations):
        col_idx = idx % 2
        row_idx = idx // 2
        x = 0.8 + col_idx * (card_w + 0.233)
        y = 1.8 + row_idx * (card_h + 0.2)
        add_card(s4, x, y, card_w, card_h)

        tb = s4.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(card_w - 0.4), Inches(card_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = tag
        p_t.font.name = FONT_MONO
        p_t.font.size = Pt(10)
        p_t.font.bold = True
        p_t.font.color.rgb = col

        p_s = tf.add_paragraph()
        p_s.text = stat
        p_s.font.name = FONT_HEADLINE
        p_s.font.size = Pt(16)
        p_s.font.bold = True
        p_s.font.color.rgb = TEXT_WHITE
        p_s.space_before = Pt(3)

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(4)

    set_speaker_notes(s4, "Our defensibility rests on four systems-level engineering breakthroughs that we have already built and verified in the codebase. First, our Speculative Fast-Draft Engine: we use local open-source models to draft code at zero token cost and invoke expensive frontier models only for compact verification diffs—slashing token costs by over 70%. Second, our Ponytail Anti-Overengineering Engine: a 5-step YAGNI decision ladder that automatically rejects bloated diffs. Third, our Rust Runner Supervisor with mode 0600 atomic outboxes. And fourth, our zero-DevOps embedded database that boots on `pnpm dev` in under 3 minutes.")

    # =========================================================================
    # SLIDE 05: COMPETITIVE MATRIX (BEATING PAPERCLIP AI)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s5)
    add_header(s5, 5, TOTAL_SLIDES, "COMPETITIVE LANDSCAPE",
               "GeetorusAI vs. Paperclip AI, OpenHands, Cursor, and LangGraph",
               "Decisive victory on cost efficiency, durable recovery, and turnkey onboarding.")

    table_shape = s5.shapes.add_table(7, 6, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.0))
    tbl = table_shape.table
    tbl.columns[0].width = Inches(2.2)
    tbl.columns[1].width = Inches(1.1)
    tbl.columns[2].width = Inches(1.0)
    tbl.columns[3].width = Inches(1.0)
    tbl.columns[4].width = Inches(1.1)
    tbl.columns[5].width = Inches(1.1)

    headers = ["FEATURE / CAPABILITY", "GEETORUS", "PAPERCLIP", "OPENHANDS", "CURSOR", "LANGGRAPH"]
    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PANEL_BG_ALT
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.name = FONT_MONO
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN if c_idx == 1 else TEXT_WHITE

    matrix_rows = [
        ("Speculative Fast-Draft", "YES (70%+ Drop)", "NO (Frontier Only)", "NO", "Partial (Cache)", "NO"),
        ("Anti-Overengineering Engine", "YES (Ponytail)", "NO", "NO", "NO", "NO"),
        ("Zero-DevOps Embedded DB", "YES (Postgres)", "NO (Bring DB)", "NO (Docker)", "NO (Cloud)", "NO (Custom)"),
        ("Rust Runner Outbox Protocol", "YES (Mode 0600)", "NO (Node IPC)", "NO (Container)", "Managed Cloud", "NO (User DB)"),
        ("Turnkey Company Templates", "YES (17 Ready)", "YES (Blank Canvas)", "NO", "NO", "NO (Crews)"),
        ("Human Approval Gates (HITL)", "YES (+ Reaper)", "YES (Basic)", "CLI Only", "Prompts Only", "HumanNode")
    ]
    for r_idx, row in enumerate(matrix_rows, start=1):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = PANEL_BG if r_idx % 2 == 0 else PANEL_BG_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = FONT_BODY
            p.font.size = Pt(9.5)
            p.font.bold = (c_idx == 1 or c_idx == 0)
            if c_idx == 1:
                p.font.color.rgb = ACCENT_GREEN
            elif "NO" in val:
                p.font.color.rgb = TEXT_DIM
            else:
                p.font.color.rgb = TEXT_WHITE

    add_card(s5, 8.5, 1.8, 4.033, 5.0, title="THE COMPETITIVE ADVANTAGE")
    tb_m = s5.shapes.add_textbox(Inches(8.7), Inches(2.2), Inches(3.6), Inches(4.4))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True

    moats = [
        ("70%+ CHEAPER INFERENCE:", "Paperclip calls frontier models on every turn. Geetorus uses local models for drafts, resulting in dramatic cost savings."),
        ("ZERO-DEVOPS BOOTSTRAP:", "Paperclip requires manual Docker and Postgres provisioning. Geetorus boots embedded Postgres automatically on 'pnpm dev'."),
        ("SOVEREIGN AIR-GAPPED:", "Supports 14 local and cloud adapters. Enterprise customers retain complete control over private code without cloud leakage.")
    ]
    for idx, (m_t, m_d) in enumerate(moats):
        p = tf_m.paragraphs[0] if idx == 0 else tf_m.add_paragraph()
        p.text = m_t
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_AMBER
        if idx > 0:
            p.space_before = Pt(12)

        p_d = tf_m.add_paragraph()
        p_d.text = m_d
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(3)

    set_speaker_notes(s5, "Against Paperclip AI, GeetorusAI wins decisively on economics, code quality, and time-to-value. Paperclip passes full context to expensive models on every turn. Geetorus's speculative drafting slashes token costs by over 70%. Furthermore, Paperclip requires Docker and DB administration, whereas Geetorus boots in 3 minutes via embedded PostgreSQL.")

    # =========================================================================
    # SLIDE 06: MARKET SIZE & THE 2026 INFLECTION
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s6)
    add_header(s6, 6, TOTAL_SLIDES, "MARKET OPPORTUNITY",
               "$10.9B Global AI Agent Market Scaling at 49.6% CAGR",
               "Sourced from Grand View Research & Gartner 2026 Enterprise Agentic Studies.")

    add_metric_callout(s6, 0.8, 1.8, 3.75, 2.1, "$10.9B", "TOTAL ADDRESSABLE MARKET (TAM)",
                       "2026 Global AI Agent Market, expanding to $182.9B by 2033 (49.6% CAGR).")
    add_metric_callout(s6, 4.79, 1.8, 3.75, 2.1, "$2.8B", "SERVICEABLE ADDRESSABLE MARKET (SAM)",
                       "Enterprise Agent Orchestration, Governance & Control Plane Software.", num_color=ACCENT_AMBER)
    add_metric_callout(s6, 8.78, 1.8, 3.75, 2.1, "$42.0M", "TARGET OBTAINABLE MARKET (SOM)",
                       "Bottom-up target: 1,400 mid-market engineering teams x $30k ACV across 24 mo.", num_color=ACCENT_GREEN)

    add_card(s6, 0.8, 4.1, 5.7, 2.7, title="TAM/SAM/SOM DERIVATION BASIS")
    tb_m = s6.shapes.add_textbox(Inches(1.0), Inches(4.5), Inches(5.3), Inches(2.1))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True
    m_calc = [
        ("TAM ($10.9B):", "Global enterprise AI spending shifting rapidly from chatbots to autonomous coding fleets."),
        ("SAM ($2.8B):", "26% of enterprise software spend allocated to security, orchestration, and agent governance."),
        ("SOM ($42.0M):", "Targeting 1,400 mid-market software companies at a blended ACV of $30,000 across 24 months.")
    ]
    for idx, (t, d) in enumerate(m_calc):
        p = tf_m.paragraphs[0] if idx == 0 else tf_m.add_paragraph()
        p.text = f"• {t} {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_WHITE
        if idx > 0:
            p.space_before = Pt(5)

    add_card(s6, 6.7, 4.1, 5.833, 2.7, title="THE 2026 INFLECTION: WHY NOW?")
    tb_wn = s6.shapes.add_textbox(Inches(6.9), Inches(4.5), Inches(5.4), Inches(2.1))
    tf_wn = tb_wn.text_frame
    tf_wn.word_wrap = True
    wn_points = [
        ("Graduation from Prompting to Agents:", "Software teams are transitioning from single-prompt chat to long-running autonomous tasks."),
        ("Gartner Project Cancellation Warning:", "40%+ of enterprise agent projects fail due to zero spending caps and untrusted execution."),
        ("Dual-Corridor Commercial Velocity:", "High R&D engineering velocity in India paired with high-ACV recurring revenue contracts in the US.")
    ]
    for idx, (t, d) in enumerate(wn_points):
        p = tf_wn.paragraphs[0] if idx == 0 else tf_wn.add_paragraph()
        p.text = f"★ {t} {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_WHITE
        if idx > 0:
            p.space_before = Pt(5)

    set_speaker_notes(s6, "Let's look at the market timing. According to Grand View Research, the global autonomous AI agent market sits at $10.9 Billion in 2026, compounding at a 49.6% annual growth rate toward $182 Billion by 2033. Within this macro market, Gartner reports that enterprise spend on orchestration, governance, and control planes represents roughly 26% of software budgets—giving us a $2.8 Billion Serviceable Addressable Market. Over the next 24 months, our bottom-up model targets a Serviceable Obtainable Market of $42 Million by capturing 1,400 mid-market engineering teams.")

    # =========================================================================
    # SLIDE 07: BUSINESS MODEL & PRICING TIERS
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s7)
    add_header(s7, 7, TOTAL_SLIDES, "BUSINESS MODEL",
               "Open-Core Monetization Engine & High LTV/CAC Efficiency",
               "Proven developer-first open-core model (Supabase, PostHog, Docker playbook).")

    tier_w = 2.75
    tier_gap = 0.2
    tiers = [
        ("COMMUNITY (OSS)", "$0", "Free Forever",
         "Single-node self-hosted, embedded Postgres, 14 adapters, basic MCP tools, community support.",
         TEXT_WHITE),
        ("PRO TIER", "$49", "/ developer / mo",
         "Speculative Fast-Drafting, Git worktree synchronization, priority issue scheduling.",
         ACCENT_CYAN),
        ("TEAMS TIER", "$199", "/ team / mo (5 seats)",
         "Departmental org charts, Discord/Slack sync, shared company memory, team-wide budget caps.",
         ACCENT_AMBER),
        ("ENTERPRISE TIER", "$1,200+", "/ company / mo base",
         "Air-gapped VPC deployment, SAML 2.0 / SSO, PostgreSQL Row-Level Security, custom SLA.",
         ACCENT_GREEN)
    ]
    for idx, (t_name, price, per, features, col) in enumerate(tiers):
        x = 0.8 + idx * (tier_w + tier_gap)
        add_card(s7, x, 1.8, tier_w, 2.9)
        tb = s7.shapes.add_textbox(Inches(x + 0.15), Inches(1.95), Inches(tier_w - 0.3), Inches(2.6))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = t_name
        p_t.font.name = FONT_MONO
        p_t.font.size = Pt(10)
        p_t.font.bold = True
        p_t.font.color.rgb = col

        p_p = tf.add_paragraph()
        p_p.text = price
        p_p.font.name = FONT_HEADLINE
        p_p.font.size = Pt(24)
        p_p.font.bold = True
        p_p.font.color.rgb = TEXT_WHITE
        p_p.space_before = Pt(2)

        p_sub = tf.add_paragraph()
        p_sub.text = per
        p_sub.font.name = FONT_BODY
        p_sub.font.size = Pt(9)
        p_sub.font.color.rgb = TEXT_MUTED

        p_f = tf.add_paragraph()
        p_f.text = features
        p_f.font.name = FONT_BODY
        p_f.font.size = Pt(8.5)
        p_f.font.color.rgb = TEXT_MUTED
        p_f.space_before = Pt(6)

    # Bottom Row: Modeled Unit Economics & Verified Traction
    add_card(s7, 0.8, 4.9, 5.7, 1.9, title="TARGET UNIT ECONOMICS (OPEN-CORE BENCHMARK)")
    tb_ue = s7.shapes.add_textbox(Inches(1.0), Inches(5.3), Inches(5.3), Inches(1.3))
    tf_ue = tb_ue.text_frame
    tf_ue.word_wrap = True
    ue_stats = [
        ("Cost Per Completed Task:", "$0.15 (vs. $1.20+ for competitors using direct frontier models)."),
        ("Blended CAC & LTV Target:", "CAC Target: ~$320 (Organic open-source inbound) | LTV: ~$4,800."),
        ("Modeled LTV / CAC & Payback:", "15.0x LTV/CAC Ratio | Payback period: 2.8 Months.")
    ]
    for idx, (t, d) in enumerate(ue_stats):
        p = tf_ue.paragraphs[0] if idx == 0 else tf_ue.add_paragraph()
        p.text = f"★ {t} {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(9)
        p.font.color.rgb = TEXT_WHITE
        if idx > 0:
            p.space_before = Pt(3)

    add_card(s7, 6.7, 4.9, 5.833, 1.9, title="VERIFIED ENGINEERING TRACTION")
    tb_tr = s7.shapes.add_textbox(Inches(6.9), Inches(5.3), Inches(5.4), Inches(1.3))
    tf_tr = tb_tr.text_frame
    tf_tr.word_wrap = True
    tr_stats = [
        ("17 Turnkey Company Templates:", "Production-ready engineering, security, and QA teams importable in 1 click."),
        ("2,179 Automated Tests Passing:", "Rigorous Vitest, Playwright, and Promptfoo coverage across all monorepo packages."),
        ("16 Production Subsystems Verified:", "Complete self-hosted control plane running live with zero external cloud dependencies.")
    ]
    for idx, (t, d) in enumerate(tr_stats):
        p = tf_tr.paragraphs[0] if idx == 0 else tf_tr.add_paragraph()
        p.text = f"● {t} {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(9)
        p.font.color.rgb = TEXT_WHITE
        if idx > 0:
            p.space_before = Pt(3)

    set_speaker_notes(s7, "Our commercialization strategy follows the proven open-core playbook of Supabase and Docker. Individual developers adopt our free Community Edition. When teams want shared memory and Slack bridges, they upgrade to Teams at $199/month. And when CISOs require air-gapped VPCs and compliance audit trails, they purchase Enterprise starting at $1,200/month. Because our open-source core drives viral organic inbound, our target unit economics project a Customer Acquisition Cost of roughly $320 against a $4,800 Lifetime Value—delivering a top-tier 15x LTV/CAC ratio.")

    # =========================================================================
    # SLIDE 08: FINANCIAL PROJECTIONS (YEAR 1 - YEAR 3)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s8)
    add_header(s8, 8, TOTAL_SLIDES, "FINANCIAL PROJECTIONS",
               "Targeting $4.2M ARR Run-Rate by Month 36 with 85% Gross Margins",
               "Forward-looking pro-forma model grounded in conservative 2.0% - 2.5% developer conversion rates.")

    add_metric_callout(s8, 0.8, 1.8, 3.75, 2.1, "$174K", "YEAR 1 ARR TARGET",
                       "Initial 50 Teams ($199/mo) + 5 Enterprise Pilots ($1,200/mo).")
    add_metric_callout(s8, 4.79, 1.8, 3.75, 2.1, "$1.2M", "YEAR 2 ARR (SERIES A READY)",
                       "350 Teams + 35 Enterprise Accounts across dual US/India corridors.", num_color=ACCENT_AMBER)
    add_metric_callout(s8, 8.78, 1.8, 3.75, 2.1, "$4.2M", "YEAR 3 ARR TARGET",
                       "1,100 Teams + 120 Enterprise Accounts + Agent Template Marketplace.", num_color=ACCENT_GREEN)

    table_fin = s8.shapes.add_table(5, 5, Inches(0.8), Inches(4.1), Inches(11.733), Inches(2.7))
    t_f = table_fin.table
    t_f.columns[0].width = Inches(3.333)
    t_f.columns[1].width = Inches(2.1)
    t_f.columns[2].width = Inches(2.1)
    t_f.columns[3].width = Inches(2.1)
    t_f.columns[4].width = Inches(2.1)

    fin_headers = ["FINANCIAL METRIC", "YEAR 1 (Q4 2026)", "YEAR 2 (Q4 2027)", "YEAR 3 (Q4 2028)", "BENCHMARK BASIS"]
    for c_idx, h_text in enumerate(fin_headers):
        cell = t_f.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PANEL_BG_ALT
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.name = FONT_MONO
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN if c_idx == 0 else TEXT_WHITE

    fin_rows = [
        ("Annual Recurring Revenue (ARR Target)", "$174,000", "$1,240,000", "$4,200,000", "Top-Quartile SaaS Target"),
        ("Gross Margin Target (%)", "82.5%", "85.2%", "87.0%", "Open-Core SaaS Model"),
        ("Net Revenue Retention (NRR Target)", "115%", "128%", "135%", "Seat Expansion Model"),
        ("Paid Customers (Teams & Enterprise)", "55", "385", "1,220", "2.5% Conversion Model")
    ]
    for r_idx, row in enumerate(fin_rows, start=1):
        for c_idx, val in enumerate(row):
            cell = t_f.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = PANEL_BG if r_idx % 2 == 0 else PANEL_BG_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = FONT_BODY
            p.font.size = Pt(9.5)
            p.font.bold = (c_idx == 0)
            p.font.color.rgb = ACCENT_GREEN if c_idx == 3 else TEXT_WHITE

    set_speaker_notes(s8, "Here is our bottom-up financial pro-forma model. We are deliberately conservative in our assumptions, modeling a standard 2.0% to 2.5% free-to-paid developer conversion rate. In Year 1, we target $174,000 in ARR by converting our initial 50 Teams accounts and 5 enterprise pilot designs. In Year 2, we scale across our US and India sales corridors to 350 Teams and 35 Enterprise accounts, reaching $1.24 Million in ARR—the benchmark for Series A institutional financing. By Year 3, we target $4.2 Million in ARR across 1,200 paid customers.")

    # =========================================================================
    # SLIDE 09: TECHNICAL ARCHITECTURE & SOVEREIGN TOPOLOGY
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s9)
    add_header(s9, 9, TOTAL_SLIDES, "SYSTEM ARCHITECTURE",
               "Production-Proven Monorepo Architecture: Built, Audited, and Verified",
               "16 Verified subsystems across Node/Express API, Drizzle ORM, and Rust Runner.")

    arch_layers = [
        ("1 // CLIENT SURFACES", "React 19 SPA (Port 3100) + geetorusai CLI + Multi-Channel Sync (Discord / Slack / Teams / TG)."),
        ("2 // API & GOVERNANCE", "Express Gateway with JWT RBAC, Financial Budget Hard-Stops, and HITL Approval Gate State Machine."),
        ("3 // INTELLIGENCE KERNEL", "Speculative Fast-Draft Engine (Ollama qwen2.5-coder:7b) + Ponytail Decision Ladder + Hybrid Model Router."),
        ("4 // RUNTIME SUPERVISOR", "Rust Runner Supervisor with Mode 0600 Private Outbox, HMAC-SHA-256 Auth, and Git Worktree Sandboxes."),
        ("5 // SOVEREIGN PERSISTENCE", "Embedded / External PostgreSQL (137 Drizzle Tables), Hybrid BM25/Vector Memory, Hourly Automated Gzip Backups.")
    ]
    layer_h = 0.95
    for idx, (title_l, desc_l) in enumerate(arch_layers):
        y = 1.8 + idx * (layer_h + 0.1)
        add_card(s9, 0.8, y, 11.733, layer_h)
        tb = s9.shapes.add_textbox(Inches(1.0), Inches(y + 0.12), Inches(11.3), Inches(layer_h - 0.24))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = title_l
        p0.font.name = FONT_MONO
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = ACCENT_CYAN

        p1 = tf.add_paragraph()
        p1.text = desc_l
        p1.font.name = FONT_BODY
        p1.font.size = Pt(10)
        p1.font.color.rgb = TEXT_WHITE
        p1.space_before = Pt(2)

    set_speaker_notes(s9, "For technical due diligence, here is our 5-tier architecture. At Tier 1, our client surfaces unify React 19 web dashboards, command-line tooling, and chat bridges. At Tier 2, our Express API gateway enforces JWT role-based access control, financial budget hard-stops, and approval state machines. At Tier 3, our intelligence kernel coordinates speculative fast-drafting across 14 provider adapters. At Tier 4, our Rust runner supervisor maintains mode 0600 private atomic outboxes and provisions isolated Git worktrees. And at Tier 5, state is anchored in 137 PostgreSQL relational tables.")

    # =========================================================================
    # SLIDE 10: SPECULATIVE FAST-DRAFT ENGINE DEEP-DIVE
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s10)
    add_header(s10, 10, TOTAL_SLIDES, "THE SPECULATIVE ENGINE",
               "Dual-Model Fast Drafting & Smart Verification: 70%+ Lower Token Cost",
               "Empirically validated with 16 automated tests in packages/adapter-utils/src/speculative-engine.test.ts.")

    steps = [
        ("STAGE 1: TASK CLASSIFICATION", "Evaluates task complexity. Direct execution for simple queries; speculative pipeline for coding tasks.", ACCENT_CYAN),
        ("STAGE 2: LOCAL FAST DRAFT ($0)", "Invokes local Ollama model (qwen2.5-coder:7b) to generate candidate unified diff patch (200-400 tokens).", ACCENT_GREEN),
        ("STAGE 3: ZERO-COST PRE-CHECK", "Deterministically blocks syntax errors, path traversals, and protected files (.env, keys) at 0 token spend.", ACCENT_AMBER),
        ("STAGE 4: SMART FRONTIER VERIFY", "Sends candidate diff to Claude 3.5 Sonnet for compact structured JSON verification: { approved, critique }.", ACCENT_BLUE),
        ("STAGE 5: BOUNDED REFINEMENT", "Single retry turn if critique provided; automatic fallback to direct frontier if rejected. 70%+ net savings logged.", ACCENT_GREEN)
    ]
    s_w = 2.2
    s_gap = 0.18
    for idx, (st_title, st_desc, col) in enumerate(steps):
        x = 0.8 + idx * (s_w + s_gap)
        add_card(s10, x, 1.8, s_w, 4.9)
        tb = s10.shapes.add_textbox(Inches(x + 0.15), Inches(2.0), Inches(s_w - 0.3), Inches(4.4))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = st_title
        p.font.name = FONT_MONO
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = col

        p_desc = tf.add_paragraph()
        p_desc.text = st_desc
        p_desc.font.name = FONT_BODY
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = TEXT_MUTED
        p_desc.space_before = Pt(8)

    set_speaker_notes(s10, "Slide 10 details our core economic moat. In Stage 1, we classify task complexity. In Stage 2, a local Ollama model drafts the patch in under 4 seconds at zero external token cost. In Stage 3, our deterministic pre-validator blocks syntax errors, path traversal attempts, and protected files like .env or private keys at zero token spend before any verification call. In Stage 4, Claude 3.5 Sonnet performs compact, structured JSON verification. Across our automated test suite, this pipeline logs over 70% token savings while preserving 100% code completion quality.")

    # =========================================================================
    # SLIDE 11: SECURITY, GOVERNANCE & AUDITABILITY
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s11)
    add_header(s11, 11, TOTAL_SLIDES, "ENTERPRISE SECURITY",
               "STRIDE Threat-Modeled Architecture & Least-Privilege Protection",
               "Designed for strict enterprise data sovereignty and audit compliance.")

    sec_cards = [
        ("AES-GCM ENCRYPTED SECRET VAULT", "API keys and database credentials encrypted locally with AES-256-GCM. Automatic regex stdout stream redaction prevents key leaks in logs."),
        ("HUMAN APPROVAL STATE MACHINE", "High-risk tool invocations (git push, rm, curl) trigger an Amber state. Stale approvals automatically reaped after expiration window."),
        ("TENANCY & PLANNED RLS POLICIES", "Current: Application-level company scoping. Phase 6 Roadmap: Native PostgreSQL Row-Level Security (RLS) DDL for engine-level tenant containment."),
        ("PROMPT INJECTION XML SHIELD", "Retrieved memories enclosed in structured <untrusted_retrieved_context> tags with automated XML breakout sanitization.")
    ]
    s_card_w = 5.75
    s_card_h = 2.35
    for idx, (sc_title, sc_desc) in enumerate(sec_cards):
        col_idx = idx % 2
        row_idx = idx // 2
        x = 0.8 + col_idx * (s_card_w + 0.233)
        y = 1.8 + row_idx * (s_card_h + 0.2)
        add_card(s11, x, y, s_card_w, s_card_h)

        tb = s11.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(s_card_w - 0.4), Inches(s_card_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = sc_title
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = ACCENT_AMBER

        p_d = tf.add_paragraph()
        p_d.text = sc_desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(6)

    set_speaker_notes(s11, "Security is central to our value proposition. We store API keys in an AES-256-GCM encrypted vault and redact secrets in real time from stdout process streams. Destructive commands are trapped in our approval state machine, with an automated reaper daemon preventing stale approvals from locking queues. While our current release enforces strict application-level tenant scoping, our Phase 6 roadmap introduces native PostgreSQL Row-Level Security DDL.")

    # =========================================================================
    # SLIDE 12: PRODUCT ROADMAP (PHASES 1–7)
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s12)
    add_header(s12, 12, TOTAL_SLIDES, "STRATEGIC ROADMAP",
               "12-Month Execution Roadmap: Hardening, Governance-as-Code & Scale",
               "Clear engineering milestones tied directly to revenue growth and enterprise procurement.")

    phases = [
        ("PHASE 1 (M 0-1)", "Critical Stability & Fixes", "Decompose router monolith, auto-clean stale Windows Postgres PID, split 67k-line test file.", ACCENT_CYAN),
        ("PHASE 2 (M 1-3)", "Core Reliability", "Harden WSS production runner bridge with mTLS; formalize automated runner chaos test suite in CI.", ACCENT_BLUE),
        ("PHASE 3 (M 3-5)", "Essential Features", "Launch interactive Memory Librarian UI; 1-click company onboarding wizard; CFO cost export.", ACCENT_GREEN),
        ("PHASE 4 (M 5-7)", "Strategic Differentiators", "AST compiler auto-repair loop; dynamic Anthropic/OpenAI prompt caching (90% history drop).", ACCENT_AMBER),
        ("PHASE 5 (M 7-9)", "Ecosystem Expansion", "Interactive approval buttons in Slack/Discord; universal Model Context Protocol (MCP) hub.", ACCENT_CYAN),
        ("PHASE 6 (M 9-11)", "Enterprise Hardening", "PostgreSQL native Row-Level Security (RLS); Firecracker/gVisor microVM sandbox driver.", ACCENT_GREEN)
    ]
    p_w = 3.75
    p_h = 2.35
    for idx, (p_tag, p_name, p_desc, col) in enumerate(phases):
        col_idx = idx % 3
        row_idx = idx // 3
        x = 0.8 + col_idx * (p_w + 0.24)
        y = 1.8 + row_idx * (p_h + 0.2)
        add_card(s12, x, y, p_w, p_h)

        tb = s12.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(p_w - 0.4), Inches(p_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = p_tag
        p.font.name = FONT_MONO
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = col

        p_n = tf.add_paragraph()
        p_n.text = p_name
        p_n.font.name = FONT_HEADLINE
        p_n.font.size = Pt(14)
        p_n.font.bold = True
        p_n.font.color.rgb = TEXT_WHITE
        p_n.space_before = Pt(3)

        p_d = tf.add_paragraph()
        p_d.text = p_desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(4)

    set_speaker_notes(s12, "Our 12-month engineering master plan is structured into seven distinct delivery phases. We are currently completing Phase 1 critical stability fixes. In Months 1 to 3, Phase 2 hardens our WSS runner bridge with mutual TLS. In Months 3 to 5, Phase 3 delivers our interactive Memory Librarian UI and 1-click onboarding wizard. In Months 5 to 7, Phase 4 introduces our AST compiler auto-repair loop. And in Months 9 to 11, Phase 6 introduces PostgreSQL Row-Level Security and Linux Firecracker microVM sandboxing.")

    # =========================================================================
    # SLIDE 13: LEADERSHIP & ENGINEERING HUB
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s13)
    add_header(s13, 13, TOTAL_SLIDES, "FOUNDING TEAM",
               "Deep Systems Architecture & Ethical Hacking Heritage",
               "Technical leadership supported by a 20-person core engineering and research contributor network.")

    add_card(s13, 0.8, 1.8, 5.7, 5.0, title="FOUNDER & LEADERSHIP")
    tb_ldr = s13.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf_ldr = tb_ldr.text_frame
    tf_ldr.word_wrap = True

    p0 = tf_ldr.paragraphs[0]
    p0.text = "UDHAYA KUMAR"
    p0.font.name = FONT_HEADLINE
    p0.font.size = Pt(20)
    p0.font.bold = True
    p0.font.color.rgb = TEXT_WHITE

    p0_sub = tf_ldr.add_paragraph()
    p0_sub.text = "Founder & Chief Technology Officer, GeetorusAI"
    p0_sub.font.name = FONT_MONO
    p0_sub.font.size = Pt(11)
    p0_sub.font.color.rgb = ACCENT_CYAN
    p0_sub.space_before = Pt(2)

    ldr_pts = [
        ("Systems & Security Pedigree:", "Deep background in distributed systems, kernel interfaces, compiler AST analysis, and offensive cybersecurity."),
        ("The Sovereign Mission:", "Passionate about providing developers with self-hosted, un-censorable, cost-efficient autonomous computing substrates."),
        ("Engineering Hub Advantage:", "Core engineering hub in Tamil Nadu, India provides world-class systems talent and rapid iteration velocity at 1/5th Silicon Valley burn rate.")
    ]
    for idx, (t, d) in enumerate(ldr_pts):
        p = tf_ldr.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_AMBER
        p.space_before = Pt(10)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(10)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    add_card(s13, 6.7, 1.8, 5.833, 5.0, title="THE ENGINEERING & CONTRIBUTOR ADVANTAGE")
    tb_eng = s13.shapes.add_textbox(Inches(6.9), Inches(2.2), Inches(5.4), Inches(4.4))
    tf_eng = tb_eng.text_frame
    tf_eng.word_wrap = True

    eng_pts = [
        ("EXTENDED RESEARCH & CONTRIBUTOR NETWORK:", "Supported by a network of 20 systems researchers and engineers specializing in Rust, TypeScript compilers, and PostgreSQL."),
        ("EXTREME CAPITAL EFFICIENCY:", "Built a verified 16-subsystem control plane with 2,179 automated tests on lean bootstrap funding prior to institutional raising."),
        ("PROVEN SHIP CADENCE:", "Shipped 14 model adapters, embedded PostgreSQL runtime, and speculative drafting ahead of venture-backed peers.")
    ]
    for idx, (t, d) in enumerate(eng_pts):
        p = tf_eng.paragraphs[0] if idx == 0 else tf_eng.add_paragraph()
        p.text = f"● {t}"
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_GREEN
        if idx > 0:
            p.space_before = Pt(12)

        p_d = tf_eng.add_paragraph()
        p_d.text = d
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(3)

    set_speaker_notes(s13, "GeetorusAI was founded by Udhaya Kumar, an elite systems architect with a deep background in distributed kernels, compiler AST analysis, and offensive cybersecurity. Our technical core is supported by an extended network of 20 systems engineers and researchers based in Tamil Nadu, India. Prior to raising institutional capital, our team built 16 verified subsystems, 137 relational tables, and 2,179 automated tests on lean bootstrap funding.")

    # =========================================================================
    # SLIDE 14: THE ASK & USE OF FUNDS
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s14)
    add_header(s14, 14, TOTAL_SLIDES, "THE INVESTMENT ASK",
               "Target Seed Financing: $1,500,000 USD for 15.0% Equity ($10M Post-Money)",
               "18–24 Months runway to scale enterprise ARR to $1.2M+ and achieve Series A readiness.")

    add_metric_callout(s14, 0.8, 1.8, 3.75, 2.0, "$1.5M", "SEED ROUND FINANCING ASK",
                       "15.0% Preferred Equity offered at an implied $10.0M post-money valuation.")
    add_metric_callout(s14, 4.79, 1.8, 3.75, 2.0, "18-24 MO", "RUNWAY TO SERIES A",
                       "Targeting $1.2M ARR run-rate and Series A qualification by Q4 2027.", num_color=ACCENT_AMBER)
    add_metric_callout(s14, 8.78, 1.8, 3.75, 2.0, "85% MARGIN", "HIGH GROSS MARGIN TARGET",
                       "Self-hosted distribution and speculative token optimization drive profitability.", num_color=ACCENT_GREEN)

    add_card(s14, 0.8, 4.0, 5.7, 2.8, title="USE OF FUNDS ALLOCATION")
    tb_uof = s14.shapes.add_textbox(Inches(1.0), Inches(4.4), Inches(5.3), Inches(2.2))
    tf_uof = tb_uof.text_frame
    tf_uof.word_wrap = True
    uof = [
        ("45% // CORE SYSTEMS & R&D ($675K):", "Harden WSS mTLS bridge, AST compiler auto-repair, and Linux microVM sandboxes."),
        ("35% // GO-TO-MARKET & DEVREL ($525K):", "Expand developer advocacy, technical workshops, and enterprise pilot sales in US and India."),
        ("20% // COMPLIANCE & SECURITY ($300K):", "Achieve SOC2 Type II, ISO 27001 certifications; independent external penetration audit.")
    ]
    for idx, (t, d) in enumerate(uof):
        p = tf_uof.paragraphs[0] if idx == 0 else tf_uof.add_paragraph()
        p.text = t
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(6)

        p_d = tf_uof.add_paragraph()
        p_d.text = d
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(9)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(2)

    add_card(s14, 6.7, 4.0, 5.833, 2.8, title="EXIT HORIZONS & STRATEGIC OUTCOMES")
    tb_ex = s14.shapes.add_textbox(Inches(6.9), Inches(4.4), Inches(5.4), Inches(2.2))
    tf_ex = tb_ex.text_frame
    tf_ex.word_wrap = True
    exits = [
        ("Strategic DevSecOps Acquisition:", "High-multiple acquisition by enterprise DevOps platforms (GitLab, Atlassian, Microsoft, Datadog)."),
        ("Hyperscaler Cloud Infrastructure Exit:", "Natural strategic acquisition target for AWS, Google Cloud, or Oracle Cloud expanding agentic control planes."),
        ("Standalone Sovereign IPO:", "Capital-efficient expansion to $50M+ ARR as the default enterprise virtual company operating system.")
    ]
    for idx, (t, d) in enumerate(exits):
        p = tf_ex.paragraphs[0] if idx == 0 else tf_ex.add_paragraph()
        p.text = f"★ {t}"
        p.font.name = FONT_BODY
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        if idx > 0:
            p.space_before = Pt(5)

        p_d = tf_ex.add_paragraph()
        p_d.text = d
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(9)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(1)

    set_speaker_notes(s14, "We are raising $1.5 Million USD for 15.0% preferred equity at an implied $10 Million post-money valuation. This capital provides 18 to 24 months of runway to execute our product roadmap, expand enterprise pilots, and scale ARR past $1.2 Million. We will allocate 45% of proceeds into core systems engineering; 35% into developer relations and enterprise sales; and 20% into SOC2 Type II compliance.")

    # =========================================================================
    # SLIDE 15: CLOSING & CONTACT
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s15)
    add_header(s15, 15, TOTAL_SLIDES, "STRATEGIC CLOSING",
               "Build the Sovereign Multi-Agent Future With Us",
               "Self-Hosted, Audited, Governed AI Workforces for the Global Enterprise.")

    add_card(s15, 0.8, 1.8, 11.733, 5.0, bg_color=PANEL_BG_ALT, border_color=ACCENT_CYAN)
    tb_c = s15.shapes.add_textbox(Inches(1.2), Inches(2.2), Inches(11.0), Inches(4.3))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True

    p0 = tf_c.paragraphs[0]
    p0.text = "GEETORUSAI"
    p0.font.name = FONT_HEADLINE
    p0.font.size = Pt(36)
    p0.font.bold = True
    p0.font.color.rgb = TEXT_WHITE

    p1 = tf_c.add_paragraph()
    p1.text = "The Sovereign AI Agent Control Plane & Virtual Company Operating System"
    p1.font.name = FONT_BODY
    p1.font.size = Pt(16)
    p1.font.color.rgb = ACCENT_CYAN
    p1.space_before = Pt(6)

    p2 = tf_c.add_paragraph()
    p2.text = (
        "• Founder & CTO: Udhaya Kumar (CEO & Founder, Geetorus)\n"
        "• Core Engineering Network: Tamil Nadu, India (20 Core Researchers & Systems Contributors)\n"
        "• Code Repository: https://github.com/geetorusai/geetorus\n"
        "• Investor Data Room: Available upon request under mutual NDA\n"
        "• Live Demonstration: 'pnpm dev' boots API, UI, Migrations & Embedded Postgres in 3 seconds\n"
        "• Target Financing: $1,500,000 USD Seed Round for 15.0% Equity ($10M Post-Money Valuation)"
    )
    p2.font.name = FONT_BODY
    p2.font.size = Pt(13)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(14)

    set_speaker_notes(s15, "To conclude: the future of enterprise software engineering belongs to coordinated, governed autonomous agent organizations. GeetorusAI is leading that future with superior economics, verifiable reliability, and enterprise safety. Our codebase is available on GitHub, our live platform boots in 3 minutes via `pnpm dev`, and our comprehensive technical data room and financial models are ready for your diligence team under mutual NDA. Thank you for your time.")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"SUCCESS: Generated 15-slide Corrected Investor-Ready Pitch Deck at '{output_path}'")

if __name__ == "__main__":
    out_file = "c:/Users/mohamed farhan/testing-marketing/docs/investor-readiness/GeetorusAI_Investor_Ready_Pitch.pptx"
    create_investor_ready_pitch(out_file)

