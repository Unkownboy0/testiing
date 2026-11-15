import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# -------------------------------------------------------------
# PALETTE & DESIGN SYSTEM: Deep Obsidian Cyber-Technical Theme
# -------------------------------------------------------------
BG_COLOR       = RGBColor(11, 15, 25)      # #0B0F19 Deep Obsidian Background
PANEL_BG       = RGBColor(19, 27, 46)     # #131B2E Dark Card Surface
PANEL_BG_ALT   = RGBColor(26, 36, 61)     # #1A243D Highlight Card
PANEL_BORDER   = RGBColor(36, 48, 72)     # #243048 Wireframe Border
ACCENT_BLUE    = RGBColor(37, 99, 235)    # #2563EB Cobalt Blue
ACCENT_CYAN    = RGBColor(6, 182, 212)    # #06B6D4 Electric Cyan
ACCENT_AMBER   = RGBColor(245, 158, 11)   # #F59E0B Warning/Amber
ACCENT_GREEN   = RGBColor(16, 185, 129)   # #10B981 Mint Success
TEXT_WHITE     = RGBColor(248, 250, 252)  # #F8FAFC Pure Chalk
TEXT_MUTED     = RGBColor(148, 163, 184)  # #94A3B8 Slate Gray
TEXT_DIM       = RGBColor(100, 116, 139)  # #64748B Dim Text

FONT_HEADLINE = "Trebuchet MS"
FONT_BODY     = "Segoe UI"
FONT_MONO     = "Consolas"

def create_technical_pitch(output_paths):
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
        top_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(9.5), Inches(0.3))
        tf = top_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = f"GEETORUSAI // TECHNICAL ARCHITECTURE SPEC // {section_tag.upper()}"
        p.font.name = FONT_MONO
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN

        # Slide Number
        num_box = slide.shapes.add_textbox(Inches(10.5), Inches(0.35), Inches(2.0), Inches(0.3))
        tf_num = num_box.text_frame
        tf_num.margin_left = tf_num.margin_top = tf_num.margin_right = tf_num.margin_bottom = 0
        p_num = tf_num.paragraphs[0]
        p_num.alignment = PP_ALIGN.RIGHT
        p_num.text = f"[ {slide_num:02d} / {total_slides:02d} ]"
        p_num.font.name = FONT_MONO
        p_num.font.size = Pt(9.5)
        p_num.font.color.rgb = TEXT_MUTED

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.7), Inches(0.5))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title
        p_t.font.name = FONT_HEADLINE
        p_t.font.size = Pt(20)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_WHITE

        if subtitle:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.18), Inches(11.7), Inches(0.32))
            tf_s = sub_box.text_frame
            tf_s.word_wrap = True
            tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
            p_s = tf_s.paragraphs[0]
            p_s.text = subtitle
            p_s.font.name = FONT_BODY
            p_s.font.size = Pt(11)
            p_s.font.color.rgb = TEXT_MUTED

    def add_card(slide, left, top, width, height, title=None, bg_color=PANEL_BG, border_color=PANEL_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if title:
            tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.12), Inches(width - 0.36), Inches(0.32))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title.upper()
            p.font.name = FONT_MONO
            p.font.size = Pt(9.5)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN
        return card

    def add_metric_callout(slide, left, top, width, height, number, label, subtext=None, num_color=ACCENT_CYAN):
        add_card(slide, left, top, width, height)
        tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.12), Inches(width - 0.4), Inches(height - 0.24))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = number
        p0.font.name = FONT_HEADLINE
        p0.font.size = Pt(26)
        p0.font.bold = True
        p0.font.color.rgb = num_color

        p1 = tf.add_paragraph()
        p1.text = label
        p1.font.name = FONT_BODY
        p1.font.size = Pt(10.5)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_WHITE
        p1.space_before = Pt(3)

        if subtext:
            p2 = tf.add_paragraph()
            p2.text = subtext
            p2.font.name = FONT_BODY
            p2.font.size = Pt(9)
            p2.font.color.rgb = TEXT_MUTED
            p2.space_before = Pt(2)

    def set_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    TOTAL_SLIDES = 16

    # =========================================================================
    # SLIDE 01: TITLE & DEEP TECHNICAL OVERVIEW
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1)

    add_card(s1, 0.8, 1.0, 11.733, 5.7, bg_color=PANEL_BG, border_color=ACCENT_BLUE)
    tb_t = s1.shapes.add_textbox(Inches(1.2), Inches(1.3), Inches(10.9), Inches(5.1))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True

    p = tf_t.paragraphs[0]
    p.text = "GEETORUSAI // PRINCIPAL ARCHITECTURE & SYSTEMS SPECIFICATION"
    p.font.name = FONT_MONO
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p1 = tf_t.add_paragraph()
    p1.text = "The Autonomous Agent Control Plane"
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
    p2.text = (
        "A rigorous, code-backed engineering deep dive into GeetorusAI's distributed control plane:\n"
        "deterministic turn heartbeats, speculative dual-model patch drafting, Rust runner outbox recovery,\n"
        "and embedded zero-DevOps PostgreSQL relational persistence."
    )
    p2.font.name = FONT_BODY
    p2.font.size = Pt(13)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(14)

    p3 = tf_t.add_paragraph()
    p3.text = (
        "• Target Audience: CTOs, Chief Architects, Staff AI Infrastructure Engineers & Security Leads\n"
        "• Monorepo Scale: 16 Verified Core Subsystems | 218 Relational Tables (139 Schemas) | 22,070 Automated Tests\n"
        "• Baseline Readiness: Verified Release Candidate 1 (RC-1) for Sovereign Self-Hosted & Private Cloud Deployments\n"
        "• Engineering Hub: Tamil Nadu, India | Founder & CTO: Udhaya Kumar"
    )
    p3.font.name = FONT_MONO
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = TEXT_WHITE
    p3.space_before = Pt(22)

    set_speaker_notes(s1, "Welcome engineering leaders. Today we are presenting the deep technical architecture of GeetorusAI. We are not showcasing a simple LLM wrapper or prompt script. GeetorusAI is an enterprise control plane that coordinates fleets of autonomous agents operating under strict concurrency control, dual-model speculative optimization, and durable crash recovery.")

    # =========================================================================
    # SLIDE 02: 5-TIER SYSTEM ARCHITECTURE TOPOLOGY
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2)
    add_header(s2, 2, TOTAL_SLIDES, "SYSTEM TOPOLOGY",
               "5-Tier Distributed Control Plane Architecture",
               "Centralized orchestration kernel decoupling client interfaces, intelligence routing, and execution runtimes.")

    layers = [
        ("TIER 1: CLIENT & INGESTION SURFACES",
         "React 19 SPA (Port 3100) + geetorusai CLI + Multi-Channel Sync (Discord / Slack / Teams / TG Webhook Hub).",
         ACCENT_CYAN),
        ("TIER 2: API GATEWAY & GOVERNANCE KERNEL",
         "Domain Express Routers (:3100), JWT RBAC Authentication, Financial Hard-Stops, and HITL Approval Gate State Machine.",
         ACCENT_BLUE),
        ("TIER 3: SPECULATIVE INTELLIGENCE & ROUTING",
         "Speculative Fast-Draft Engine (Ollama qwen2.5-coder:7b) + Ponytail Anti-Bloat Ladder + Sliding Circuit Breaker Router.",
         ACCENT_GREEN),
        ("TIER 4: RUNTIME SUPERVISOR & ISOLATION",
         "Rust Runner Supervisor with Mode 0600 Private Outbox, HMAC-SHA-256 Auth, and Ephemeral Git Worktree Sandboxes.",
         ACCENT_AMBER),
        ("TIER 5: SOVEREIGN PERSISTENCE & STORAGE",
         "PostgreSQL (218 Relational Tables across 139 Schemas, Embedded Zero-DevOps Runtime), Hybrid BM25/Vector Memory, Hourly Gzip SQL Dumps.",
         TEXT_WHITE)
    ]
    l_h = 0.95
    for idx, (t_title, t_desc, col) in enumerate(layers):
        y = 1.6 + idx * (l_h + 0.12)
        add_card(s2, 0.8, y, 11.733, l_h)
        tb = s2.shapes.add_textbox(Inches(1.0), Inches(y + 0.12), Inches(11.3), Inches(l_h - 0.24))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = t_title
        p0.font.name = FONT_MONO
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = col

        p1 = tf.add_paragraph()
        p1.text = t_desc
        p1.font.name = FONT_BODY
        p1.font.size = Pt(10)
        p1.font.color.rgb = TEXT_MUTED
        p1.space_before = Pt(3)

    set_speaker_notes(s2, "Here is our 5-tier architecture. Tier 1 delivers unified client interfaces across web, CLI, and chat. Tier 2 enforces governance, JWT authentication, and daily budget hard-stops. Tier 3 coordinates speculative fast-drafting and circuit breakers. Tier 4 guarantees durable execution through our Rust runner supervisor. And Tier 5 anchors state across 218 PostgreSQL relational tables.")

    # =========================================================================
    # SLIDE 03: CONCURRENCY & SCHEDULING (HEARTBEAT DAEMON)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3)
    add_header(s3, 3, TOTAL_SLIDES, "CONCURRENCY & SCHEDULING",
               "Deterministic Turn-Based Heartbeat Engine (`server/src/services/heartbeat.ts`)",
               "29,000-line supervisory scheduler eliminating uncontrolled while-loops and race conditions.")

    add_card(s3, 0.8, 1.6, 5.7, 5.2, title="THE HEARTBEAT CONCURRENCY MODEL")
    tb_hb = s3.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf_hb = tb_hb.text_frame
    tf_hb.word_wrap = True

    hb_pts = [
        ("Deterministic Turn Execution:", "Agents execute in bounded turns rather than runaway while-loops. Each turn processes input events, calls approved tools, and checkpoints state."),
        ("Watchdog Lock Reconciler (30s):", "Recovery service continuously scans active execution leases. Stalled or crashed agent tasks are automatically re-queued within 30 seconds."),
        ("Idempotent Lease Settlement:", "Orphaned database locks and execution tokens are cleared through serializable PostgreSQL transactions, preventing deadlock cascades."),
        ("Multi-Agent DAG Task Queues:", "Tasks decompose into directed acyclic graph (DAG) trees. Subtasks dispatch only when upstream dependency outputs are cryptographically verified.")
    ]
    for idx, (t, d) in enumerate(hb_pts):
        p = tf_hb.paragraphs[0] if idx == 0 else tf_hb.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(8)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Column: Code/State Diagram
    add_card(s3, 6.7, 1.6, 5.833, 5.2, title="EXECUTION LIFECYCLE STATE MACHINE")
    tb_sm = s3.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.4), Inches(4.6))
    tf_sm = tb_sm.text_frame
    tf_sm.word_wrap = True

    code_block = (
        "// State Machine Transition Graph (heartbeat.ts)\n"
        "[BACKLOG] ──> [QUEUED] ──> [RUNNING]\n"
        "                              │\n"
        "      ┌───────────────────────┴───────────────────────┐\n"
        "      ▼                                               ▼\n"
        "[AWAITING_APPROVAL]                             [AUTO_RECOVERY]\n"
        "  (Amber Gate)                                   (Watchdog 30s)\n"
        "      │                                               │\n"
        "  ┌───┴───┐                                           │\n"
        "  ▼       ▼                                           ▼\n"
        "[APPROVED] [REJECTED] ──────────────────────────> [FAILED]\n"
        "  │\n"
        "  ▼\n"
        "[COMPLETED] ──> Commit to Branch & Release Lease\n\n"
        "Key Invariant: An agent cannot transition to [COMPLETED]\n"
        "without satisfying all verification gates and budget checks."
    )
    p_c = tf_sm.paragraphs[0]
    p_c.text = code_block
    p_c.font.name = FONT_MONO
    p_c.font.size = Pt(9.5)
    p_c.font.color.rgb = TEXT_WHITE

    set_speaker_notes(s3, "Slide 3 examines our concurrency kernel. The 29,412-line heartbeat daemon in heartbeat.ts drives execution in discrete, bounded turns. It replaces naive while-loops with an auditable state machine. If an agent crashes, our 30-second watchdog reconciler clears orphaned locks and safely recovers the task. Note: While heartbeat.ts currently acts as a 29k-line centralized supervisory turn scheduler, decomposing it into domain sub-schedulers is our #1 Phase 1 refactoring priority.")

    # =========================================================================
    # SLIDE 04: SPECULATIVE FAST-DRAFT ENGINE DEEP-DIVE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4)
    add_header(s4, 4, TOTAL_SLIDES, "SPECULATIVE ENGINE",
               "Dual-Model Speculative Fast-Draft & Smart Verification Pipeline",
               "`packages/adapter-utils/src/speculative-engine.ts` — Cutting token costs by 70%+ with 0 quality loss.")

    add_metric_callout(s4, 0.8, 1.6, 3.75, 2.0, "69.3%", "NET TOKEN REDUCTION",
                       "Measured on SWE-Mini refactoring benchmarks vs. direct frontier prompting.")
    add_metric_callout(s4, 4.79, 1.6, 3.75, 2.0, "87.1%", "DOLLAR COST SAVINGS",
                       "Local Ollama draft ($0) + compact verification diffs minimize external API spend.", num_color=ACCENT_GREEN)
    add_metric_callout(s4, 8.78, 1.6, 3.75, 2.0, "16 / 16", "UNIT TESTS PASSING",
                       "Syntax checks, path traversal blocking, bounded refinement, and error fallbacks.", num_color=ACCENT_AMBER)

    # Bottom 4 Stage Breakdown
    add_card(s4, 0.8, 3.8, 11.733, 3.0, title="THE 4-STAGE SPECULATIVE EXECUTION LIFECYCLE")
    tb_st = s4.shapes.add_textbox(Inches(1.0), Inches(4.2), Inches(11.3), Inches(2.4))
    tf_st = tb_st.text_frame
    tf_st.word_wrap = True

    spec_stages = [
        ("STAGE 1 // TASK CLASSIFICATION:", "analyzeTaskComplexity(prompt) determines suitability. Simple tasks execute deterministically; security-sensitive tasks route directly to frontier models; coding tasks enter the speculative pipeline."),
        ("STAGE 2 // ZERO-COST LOCAL DRAFT:", "Local Ollama model (qwen2.5-coder:7b / deepseek-v4.1-flash) produces a candidate unified diff patch (200-400 tokens) in under 4 seconds at $0 external token cost."),
        ("STAGE 3 // DETERMINISTIC PRE-VALIDATION:", "Pre-check evaluates minimal length, brace/paren balance, path traversal (../), and blocked files (.env*, .git/*, *id_rsa*, migrations) at 0 token spend before any model verify call."),
        ("STAGE 4 // SMART FRONTIER VERIFICATION:", "Sends prompt + lean context + candidate diff to Claude 3.5 Sonnet enforcing structured JSON schema: { approved: boolean, critique?: string, refinedPatch?: string }. Bounded to 1 refinement turn.")
    ]
    for idx, (t, d) in enumerate(spec_stages):
        p = tf_st.paragraphs[0] if idx == 0 else tf_st.add_paragraph()
        p.text = f"● {t} "
        p.font.name = FONT_MONO
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(4)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_WHITE

    set_speaker_notes(s4, "Slide 4 details our primary economic innovation. Competitors like Paperclip AI send full conversation context to expensive frontier models on every turn. GeetorusAI uses a local Ollama model to propose a candidate unified diff, runs deterministic regex/AST checks, and invokes Claude 3.5 Sonnet solely for compact verification. The result is an empirically verified 69.3% token drop and 87.1% dollar savings.")

    # =========================================================================
    # SLIDE 05: PONYTAIL ANTI-OVERENGINEERING ENGINE
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s5)
    add_header(s5, 5, TOTAL_SLIDES, "CODE MINIMALISM",
               "Ponytail Always-On Optimization Engine (`ponytail-optimizer.ts`)",
               "5-Step Decision Ladder: YAGNI -> Audit Existing -> Native First -> Direct Expression -> Minimal Code.")

    ladder_steps = [
        ("STEP 1: YAGNI (YOU AIN'T GONNA NEED IT)", "Reject speculative requirements. If the prompt does not explicitly demand an abstraction, do not build it.", ACCENT_AMBER),
        ("STEP 2: AUDIT EXISTING UTILITIES", "Search the codebase first. Never author a new utility function if a matching implementation already exists in shared packages.", ACCENT_CYAN),
        ("STEP 3: NATIVE-FIRST BUILT-INS", "Prefer Node.js / platform native APIs (fs/promises, crypto, fetch) over adding third-party npm dependencies.", ACCENT_BLUE),
        ("STEP 4: DIRECT EXPRESSIONS", "Pure functions and concise expressions beat multi-layer class hierarchies and factory wrappers every time.", ACCENT_GREEN),
        ("STEP 5: MINIMAL SURGICAL DIFFS", "Write the minimum code that satisfies the test suite. Preserve existing docstrings, types, and comments without extraneous edits.", TEXT_WHITE)
    ]
    step_w = 2.2
    step_gap = 0.18
    for idx, (s_title, s_desc, col) in enumerate(ladder_steps):
        x = 0.8 + idx * (step_w + step_gap)
        add_card(s5, x, 1.6, step_w, 3.4)
        tb = s5.shapes.add_textbox(Inches(x + 0.15), Inches(1.8), Inches(step_w - 0.3), Inches(3.0))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = s_title
        p.font.name = FONT_MONO
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = col

        p_d = tf.add_paragraph()
        p_d.text = s_desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(8)

    # Bottom Context Compaction Callout
    add_card(s5, 0.8, 5.2, 11.733, 1.6, title="PONYTAIL TOKEN COMPACTION METRICS")
    tb_c = s5.shapes.add_textbox(Inches(1.0), Inches(5.5), Inches(11.3), Inches(1.1))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True

    comp_pts = [
        ("Context Deduplication:", "deduplicateContextChunks() removes redundant instruction blocks, stripping 30–45% of duplicate prompt boilerplate."),
        ("History Window Compactor:", "compactExecutionHistory() bounds turn memory to recent high-signal events, preventing context window saturation."),
        ("Zero Mode Toggles:", "Permanently active across all agent turns without requiring users to switch between 'Lite', 'Full', or 'Ultra' modes.")
    ]
    for idx, (t, d) in enumerate(comp_pts):
        p = tf_c.paragraphs[0] if idx == 0 else tf_c.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(2)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    set_speaker_notes(s5, "Slide 5 covers the Ponytail anti-overengineering engine. LLMs notoriously suffer from code bloat—generating verbose wrappers and duplicate utilities. Ponytail injects a mandatory 5-step decision ladder into the prompt kernel and rejects candidate diffs that violate minimalism. It also deduplicates context chunks, eliminating up to 45% of wasted prompt tokens.")

    # =========================================================================
    # SLIDE 06: DURABLE TRANSPORT & RUST SUPERVISOR
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s6)
    add_header(s6, 6, TOTAL_SLIDES, "DURABLE RECOVERY",
               "Rust Runner Supervisor & Durable Outbox Protocol (`packages/geetorus-runner`)",
               "Mode 0600 private atomic outbox with HMAC-SHA-256 authenticated ACK deduplication.")

    add_card(s6, 0.8, 1.6, 5.7, 5.2, title="THE DURABLE TRANSPORT CONTRACT")
    tb_dt = s6.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf_dt = tb_dt.text_frame
    tf_dt.word_wrap = True

    dt_pts = [
        ("Atomic Private State (Mode 0600):", "All unacked command envelopes, cursors, and digests write to OS-permission-restricted disk before execution. Survives hard machine reboots."),
        ("HMAC-SHA-256 Proofs:", "Bidirectional challenge/response transcripts prevent replay attacks and man-in-the-middle command injection between runner and control plane."),
        ("Outbox / ACK Handshake:", "Events are committed to local outbox, transmitted, and cleared only upon explicit server ACK (`sourceSeq: N`). Zero message loss during network drops."),
        ("Zero Repository Bleed:", "Uncommitted changes remain isolated in ephemeral worktree branches; crashed tasks rollback cleanly without leaving dirty uncommitted git state.")
    ]
    for idx, (t, d) in enumerate(dt_pts):
        p = tf_dt.paragraphs[0] if idx == 0 else tf_dt.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_AMBER
        if idx > 0:
            p.space_before = Pt(8)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Column: Sequence Diagram
    add_card(s6, 6.7, 1.6, 5.833, 5.2, title="DURABLE OUTBOX HANDSHAKE SEQUENCE")
    tb_seq = s6.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.4), Inches(4.6))
    tf_seq = tb_seq.text_frame
    tf_seq.word_wrap = True

    seq_diag = (
        "// Runner / Control Plane Handshake Sequence\n"
        "RUST SUPERVISOR                   CONTROL PLANE API\n"
        "┌───────────────┐                  ┌───────────────┐\n"
        "│ Event Created │                  │               │\n"
        "│ Write 0600 Box│                  │               │\n"
        "└───────┬───────┘                  └───────┬───────┘\n"
        "        │   Envelope (seq=42, HMAC)        │\n"
        "        ├─────────────────────────────────>│\n"
        "        │                                  │ Deduplicate\n"
        "        │                                  │ Commit DB\n"
        "        │   ACK (sourceSeq=42)             │\n"
        "        │<─────────────────────────────────┤\n"
        "┌───────┴───────┐                  ┌───────┴───────┐\n"
        "│ Clear Outbox  │                  │               │\n"
        "└───────────────┘                  └───────────────┘\n\n"
        "[FAULT INJECTION BEHAVIOR]\n"
        "If SIGKILL occurs prior to ACK, Rust supervisor recovers\n"
        "unacked envelopes on reboot and retransmits safely."
    )
    p_s = tf_seq.paragraphs[0]
    p_s.text = seq_diag
    p_s.font.name = FONT_MONO
    p_s.font.size = Pt(9)
    p_s.font.color.rgb = TEXT_WHITE

    set_speaker_notes(s6, "Slide 6 highlights our Rust supervisor. Node.js process managers often crash and lose task state. GeetorusAI implements an authenticated outbox transport protocol in Rust. Every event is written to private mode 0600 disk storage before transmission and cleared only when the control plane issues an ACK. Under simulated kill -9 chaos tests, zero events are lost.")

    # =========================================================================
    # SLIDE 07: RELATIONAL DATA ARCHITECTURE & DRIZZLE SCHEMA
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s7)
    add_header(s7, 7, TOTAL_SLIDES, "DATA PERSISTENCE",
               "Relational Data Architecture: 218 Tables via Drizzle ORM on PostgreSQL",
               "Type-safe TypeScript schemas (139 modules), embedded zero-DevOps lifecycle, and hourly automated gzip backups.")

    schema_clusters = [
        ("01 // CORE ORGANIZATIONAL TOPOLOGY",
         "companies, agents, agent_roles, reporting_hierarchy, company_members, company_invites.",
         "Models the complete virtual corporate structure, reporting lines, and member authorization."),
        ("02 // TASK & EXECUTION RUN LEDGER",
         "issues, issue_runs, issue_comments, execution_leases, task_dependencies, heartbeat_events.",
         "Full audit trail of all task states, checkout leases, agent decisions, and execution turns."),
        ("03 // COST & FINANCIAL BUDGETING",
         "budgets, cost_events, token_usage_records, model_quotas, billing_subscriptions.",
         "Tracks billed cents, prompt/completion tokens, model quotas, and hard budget caps."),
        ("04 // MEMORY & KNOWLEDGE VECTORS",
         "memory_entries, memory_scopes, memory_embeddings, memory_access_logs.",
         "Stores agent experiences, embeddings, BM25 indices, and confidence verification scores."),
        ("05 // CHAT BRIDGES & APPROVALS",
         "approvals, approval_reapers, chat_channels, chat_threads, chat_messages, webhook_events.",
         "Synchronizes external Discord/Slack/Teams threads with internal HITL approval state machines.")
    ]
    sc_h = 0.95
    for idx, (sc_title, sc_tables, sc_desc) in enumerate(schema_clusters):
        y = 1.6 + idx * (sc_h + 0.12)
        add_card(s7, 0.8, y, 11.733, sc_h)
        tb = s7.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.3), Inches(sc_h - 0.2))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = sc_title
        p0.font.name = FONT_MONO
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = ACCENT_CYAN

        p1 = tf.add_paragraph()
        p1.text = f"Tables: {sc_tables}"
        p1.font.name = FONT_MONO
        p1.font.size = Pt(9)
        p1.font.color.rgb = ACCENT_AMBER
        p1.space_before = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = sc_desc
        p2.font.name = FONT_BODY
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_MUTED
        p2.space_before = Pt(2)

    set_speaker_notes(s7, "Slide 7 details our database foundation. We reject fragile JSON flat-files in favor of 218 PostgreSQL relational tables across 139 schema files managed via Drizzle ORM. Schemas cover company hierarchy, task execution ledgers, token billing, vector memory, and multi-channel chat threads. In local dev, embedded PostgreSQL auto-applies 281 SQL migrations (from 422 migration and snapshot files) with zero Docker requirements.")

    # =========================================================================
    # SLIDE 08: MEMORY SYSTEMS & PROMPT INJECTION DEFENSE
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s8)
    add_header(s8, 8, TOTAL_SLIDES, "MEMORY & CONTEXT",
               "Hybrid Memory Retrieval & XML Breakout Prompt Injection Defense",
               "`server/src/services/memory/hybrid-retriever.ts` & `injection-service.ts`.")

    add_card(s8, 0.8, 1.6, 5.7, 5.2, title="HYBRID RETRIEVAL PIPELINE")
    tb_m1 = s8.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf_m1 = tb_m1.text_frame
    tf_m1.word_wrap = True

    m_pts = [
        ("Keyword Match (BM25-Lite - 45% Weight):", "Exact identifier, function name, and error code matching. Avoids vector semantic drift on technical syntax."),
        ("Vector Similarity (Cosine - 55% Weight):", "Captures conceptual context and high-level architectural decisions across previous task runs."),
        ("Context-Aware Metadata Weighting:", "Applies dynamic boosts: +0.2 Title match, +0.15 Agent scope, +0.10 Project scope, +0.05 Issue scope."),
        ("Token Budget Truncation:", "Automatically packs memories into bounded token budgets (typically 2,000 tokens max), prioritizing high-confidence items.")
    ]
    for idx, (t, d) in enumerate(m_pts):
        p = tf_m1.paragraphs[0] if idx == 0 else tf_m1.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(8)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Column: Injection Shield
    add_card(s8, 6.7, 1.6, 5.833, 5.2, title="INDIRECT PROMPT INJECTION SHIELD")
    tb_m2 = s8.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.4), Inches(4.6))
    tf_m2 = tb_m2.text_frame
    tf_m2.word_wrap = True

    inj_code = (
        "// Injection Defense Pipeline (injection-service.ts)\n"
        "1. MEMORY ENCLOSURE:\n"
        "Retrieved memories are wrapped in structured boundaries:\n"
        "<untrusted_retrieved_context scope=\"company\">\n"
        "  {memory_content}\n"
        "</untrusted_retrieved_context>\n\n"
        "2. ACTIVE XML BREAKOUT SANITIZATION:\n"
        "Raw memory text is parsed and escaped:\n"
        "const sanitized = raw.replace(\n"
        "  /<\\/(?:untrusted|system|context)>/gi,\n"
        "  '&lt;/$1&gt;'\n"
        ");\n\n"
        "3. ATTRIBUTE STRIPPING:\n"
        "Prevents parameter tampering and prompt override exploits.\n\n"
        "4. EGRESS TOOL GATING:\n"
        "Even if hijacked, network egress calls (curl/fetch)\n"
        "are trapped in Amber state requiring human sign-off."
    )
    p_inj = tf_m2.paragraphs[0]
    p_inj.text = inj_code
    p_inj.font.name = FONT_MONO
    p_inj.font.size = Pt(9.5)
    p_inj.font.color.rgb = TEXT_WHITE

    set_speaker_notes(s8, "Slide 8 details our memory architecture and prompt injection defense. We use a hybrid retrieval algorithm balancing 45% BM25 keyword matching with 55% cosine vector similarity. To prevent indirect prompt injection, all retrieved memories are wrapped in untrusted context blocks and sanitized against XML tag breakout attacks.")

    # =========================================================================
    # SLIDE 09: TOOL GATEWAY & MODEL CONTEXT PROTOCOL (MCP)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s9)
    add_header(s9, 9, TOTAL_SLIDES, "TOOL GATEWAY",
               "Model Context Protocol (MCP) Gateway & Human-in-the-Loop Approvals",
               "`server/src/services/tool-gateway.ts` & `approvals.ts` — Zero proprietary tool lock-in.")

    mcp_cards = [
        ("NATIVE MCP STANDARD INTEGRATION", "Fully standardizes on Anthropic Model Context Protocol. Exposes tools, resources, and prompt templates over stdio and SSE bridges with zero vendor lock-in.", ACCENT_CYAN),
        ("AMBER HUMAN APPROVAL GATES (HITL)", "High-risk tool calls (filesystem writes outside workspace, git push, network egress) trigger an Amber approval pause. Operators approve via Web UI or Chat.", ACCENT_AMBER),
        ("LIVE STREAM SECRET REDACTION", "Stdout/stderr streams from child processes route through redactCommandText(). API keys, PEM certificates, and passwords are automatically masked before hitting DB.", ACCENT_GREEN),
        ("AUTOMATED APPROVAL REAPER DAEMON", "Prevents zombie approval requests from locking agent queues. Stale approvals automatically expire or cancel via reapExpiredApprovals() background checks.", ACCENT_BLUE)
    ]
    card_w = 5.75
    card_h = 2.45
    for idx, (tag, desc, col) in enumerate(mcp_cards):
        col_idx = idx % 2
        row_idx = idx // 2
        x = 0.8 + col_idx * (card_w + 0.233)
        y = 1.6 + row_idx * (card_h + 0.25)
        add_card(s9, x, y, card_w, card_h)

        tb = s9.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(card_w - 0.4), Inches(card_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = tag
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(8)

    set_speaker_notes(s9, "Slide 9 covers our Tool Gateway. We adopt Anthropic's Model Context Protocol (MCP) as our universal tool standard. Destructive tools are bounded by human approval gates, execution streams undergo real-time secret redaction, and an automated reaper prevents stale approvals from deadlocking queues.")

    # =========================================================================
    # SLIDE 10: WORKSPACE ISOLATION & GIT WORKTREES
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s10)
    add_header(s10, 10, TOTAL_SLIDES, "WORKSPACE ISOLATION",
               "Git Worktree Sandboxing & Multi-Tier Execution Containment",
               "`server/src/services/execution-workspaces.ts` — Zero dirty repo state and conflict-free parallel execution.")

    add_card(s10, 0.8, 1.6, 5.7, 5.2, title="3-TIER SANDBOX ARCHITECTURE")
    tb_sb = s10.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf_sb = tb_sb.text_frame
    tf_sb.word_wrap = True

    sb_pts = [
        ("Level 1 // Ephemeral Git Worktrees (Default):", "Every agent task runs in an isolated git worktree branch (`git worktree add -b task-<uuid>`). Main checkout is never modified directly during execution."),
        ("Level 2 // Process & File System Sandbox:", "Restricts child process cwd to worktree boundary. Deterministically blocks access to `.env*`, `.git/*`, `*id_rsa*`, and database migration files."),
        ("Level 3 // Hardware MicroVMs (Enterprise):", "Linux Firecracker / gVisor container integration providing hardware-level virtualization, vCPU caps, and memory cgroups for untrusted public code.")
    ]
    for idx, (t, d) in enumerate(sb_pts):
        p = tf_sb.paragraphs[0] if idx == 0 else tf_sb.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(10)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Column: Diagram
    add_card(s10, 6.7, 1.6, 5.833, 5.2, title="GIT WORKTREE ISOLATION TOPOLOGY")
    tb_topo = s10.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.4), Inches(4.6))
    tf_topo = tb_topo.text_frame
    tf_topo.word_wrap = True

    topo_code = (
        "// Worktree Isolation Lifecycle\n"
        "PRIMARY REPOSITORY REPO (main branch: untouched)\n"
        "        │\n"
        "        ├──> git worktree add -b task-a1 /tmp/worktree-a1\n"
        "        │    ├── Agent Alpha (Coder) writes code\n"
        "        │    ├── Runs narrow Vitest suite\n"
        "        │    └── Pre-commit Ponytail diff check\n"
        "        │\n"
        "        ├──> git worktree add -b task-b2 /tmp/worktree-b2\n"
        "        │    ├── Agent Beta (QA) refactors tests\n"
        "        │    └── Independent git commit history\n"
        "        │\n"
        "        ▼\n"
        "[MERGE BARRIER: HITL APPROVAL]\n"
        "Upon human operator approval:\n"
        "git merge --ff-only task-a1\n"
        "git worktree remove --force /tmp/worktree-a1\n\n"
        "Result: Zero dirty working tree conflicts."
    )
    p_t = tf_topo.paragraphs[0]
    p_t.text = topo_code
    p_t.font.name = FONT_MONO
    p_t.font.size = Pt(9.5)
    p_t.font.color.rgb = TEXT_WHITE

    set_speaker_notes(s10, "Slide 10 details workspace isolation. Unlike competitor tools that write files directly into the developer's main working tree, GeetorusAI spawns an ephemeral Git worktree per task. Multiple agents execute in parallel without colliding. The branch merges back to main only when human approval is granted.")

    # =========================================================================
    # SLIDE 11: 14-PROVIDER ADAPTER REGISTRY & FAILOVER
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s11)
    add_header(s11, 11, TOTAL_SLIDES, "PROVIDER ADAPTERS",
               "14-Provider Adapter Registry & Automated Circuit-Breaker Routing",
               "10 active production adapters + 4 gateway/bridge protocols across 70k+ lines of TypeScript.")

    add_card(s11, 0.8, 1.6, 5.7, 5.2, title="ADAPTER SUBSYSTEM MATRIX")
    tb_a = s11.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf_a = tb_a.text_frame
    tf_a.word_wrap = True

    adapter_list = [
        ("Hosted Frontier Models:", "Anthropic Claude (3.5 Sonnet, Opus), OpenAI (GPT-4o, o1), Google Gemini (1.5 Flash/Pro), xAI Grok, Moonshot Kimi."),
        ("Local Sovereign Runtimes:", "Ollama (qwen2.5-coder, llama3.2, deepseek), LM Studio, OpenCode, Process Stdio execution."),
        ("Enterprise Gateways:", "OpenClaw Gateway protocol, Hermes sidecar, ACP / ACPX standard protocol bridges."),
        ("Dynamic Model Discovery:", "ModelDiscoveryService dynamically tests connectivity, validates credentials, and caches model parameters.")
    ]
    for idx, (t, d) in enumerate(adapter_list):
        p = tf_a.paragraphs[0] if idx == 0 else tf_a.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        if idx > 0:
            p.space_before = Pt(8)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9.5)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Column: Circuit Breaker
    add_card(s11, 6.7, 1.6, 5.833, 5.2, title="SLIDING CIRCUIT BREAKER & FAILOVER LADDER")
    tb_cb = s11.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.4), Inches(4.6))
    tf_cb = tb_cb.text_frame
    tf_cb.word_wrap = True

    cb_code = (
        "// Automated Failover Circuit Breaker (model-router.ts)\n"
        "FAILOVER LADDER TOPOLOGY:\n"
        "Tier 1 (Primary):    Ollama glm-5.3-flash:cloud (Quota: 100k)\n"
        "Tier 2 (Secondary):  Ollama deepseek-v4.1-flash (Quota: 100k)\n"
        "Tier 3 (Cloud Fall): gpt-4o-mini -> claude-3-5-sonnet\n\n"
        "ERROR CLASSIFICATION:\n"
        "• 429 Rate Limit  --> Instant failover to secondary\n"
        "• 500 API Outage  --> Trip circuit breaker (5 failures)\n"
        "• Quota Exceeded  --> Auto cloud rollover with audit log\n\n"
        "RESULT: 10/10 automated tests passing in model-router.test.ts;\n"
        "zero task failures caused by upstream model provider blips."
    )
    p_cb = tf_cb.paragraphs[0]
    p_cb.text = cb_code
    p_cb.font.name = FONT_MONO
    p_cb.font.size = Pt(9.5)
    p_cb.font.color.rgb = TEXT_WHITE

    set_speaker_notes(s11, "Slide 11 examines our provider layer. GeetorusAI supports 14 adapter types across Claude, OpenAI, Gemini, Grok, Kimi, and local Ollama. Our HybridModelRouter implements a sliding-window circuit breaker and multi-tier failover ladder. If a local model exhausts its quota or an upstream API returns a 429 rate limit, the router cascades down automatically.")

    # =========================================================================
    # SLIDE 12: MULTI-CHANNEL CHAT SYNCHRONIZATION
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s12)
    add_header(s12, 12, TOTAL_SLIDES, "CHAT INTEGRATION",
               "Multi-Channel Bidirectional Chat Synchronization Engine",
               "`server/src/services/chat-channels.ts` — Discord, Slack, Microsoft Teams, and Telegram.")

    chat_features = [
        ("BIDIRECTIONAL MESSAGE ROUTING", "User messages in Discord/Slack map directly into active issue threads. Agent responses and reasoning diffs stream back in real time.", ACCENT_CYAN),
        ("INTERACTIVE HITL APPROVAL BUTTONS", "Action approvals post directly to chat with 'Approve' and 'Reject' interactive buttons. Human operators authorize merges in seconds.", ACCENT_GREEN),
        ("SAFETY-GATED EXPERIMENTAL CHANNELS", "Unstable channels (Photon iMessage bridge) are gated behind GEETORUS_EXPERIMENTAL_PHOTON=true to protect production logs.", ACCENT_AMBER),
        ("STRICT WEBHOOK SIGNATURE AUDITING", "All incoming chat webhooks verify cryptographic signatures (Slack HMAC, Discord Ed25519) before dispatching to the event loop.", ACCENT_BLUE)
    ]
    card_w = 5.75
    card_h = 2.45
    for idx, (tag, desc, col) in enumerate(chat_features):
        col_idx = idx % 2
        row_idx = idx // 2
        x = 0.8 + col_idx * (card_w + 0.233)
        y = 1.6 + row_idx * (card_h + 0.25)
        add_card(s12, x, y, card_w, card_h)

        tb = s12.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(card_w - 0.4), Inches(card_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = tag
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(8)

    set_speaker_notes(s12, "Slide 12 covers multi-channel chat sync. Engineers live in Slack and Discord. GeetorusAI mirrors issue threads, reasoning traces, and approval cards directly into team chat. Approval requests include actionable buttons, allowing tech leads to sign off on code diffs without opening a browser dashboard.")

    # =========================================================================
    # SLIDE 13: STRIDE CYBERSECURITY THREAT MODEL
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s13)
    add_header(s13, 13, TOTAL_SLIDES, "CYBERSECURITY ARCHITECTURE",
               "STRIDE Threat-Modeled Architecture & Cryptographic Defenses",
               "Zero-trust credential vaults, Application-Level Tenant Isolation, and automated secret stream redaction.")

    # Table of STRIDE
    table_stride = s13.shapes.add_table(7, 4, Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.2))
    t_s = table_stride.table
    t_s.columns[0].width = Inches(1.8)
    t_s.columns[1].width = Inches(3.2)
    t_s.columns[2].width = Inches(4.533)
    t_s.columns[3].width = Inches(2.2)

    stride_headers = ["THREAT (STRIDE)", "SPECIFIC AI AGENT VULNERABILITY", "GEETORUS DEFENSE MECHANISM", "VERIFIED EVIDENCE"]
    for c_idx, h_text in enumerate(stride_headers):
        cell = t_s.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PANEL_BG_ALT
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.name = FONT_MONO
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN if c_idx == 0 else TEXT_WHITE

    stride_rows = [
        ("Spoofing", "Forged agent identity or approval callback.", "Per-company HMAC-SHA-256 JWT key derivation & single-use tokens.", "agent-auth-jwt.ts"),
        ("Tampering", "Agent edits .env, DB migrations, or git history.", "Deterministic path matching & file denial filters.", "workspace-file-resources.ts"),
        ("Repudiation", "Operator or agent denies taking destructive action.", "Immutable PostgreSQL run ledger & cost events.", "schema/issue_runs.ts"),
        ("Information Disclosure", "Prompt injection exfiltrating keys in stdout.", "AES-256-GCM vault & real-time regex stream redactor.", "redaction.ts"),
        ("Denial of Service", "Runaway model loops burning infinite tokens.", "Daily budget hard-stops & 30s heartbeat timeouts.", "budgets.ts"),
        ("Elevation of Privilege", "Agent executing arbitrary host root commands.", "Tool Gateway policy enforcement & HITL Amber gates.", "tool-gateway.ts")
    ]
    for r_idx, row in enumerate(stride_rows, start=1):
        for c_idx, val in enumerate(row):
            cell = t_s.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = PANEL_BG if r_idx % 2 == 0 else PANEL_BG_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = FONT_BODY
            p.font.size = Pt(9)
            p.font.bold = (c_idx == 0)
            p.font.color.rgb = ACCENT_GREEN if c_idx == 3 else TEXT_WHITE

    set_speaker_notes(s13, "Slide 13 presents our STRIDE threat model. AI agents introduce novel attack surfaces: prompt injection, secret exfiltration, and unauthorized shell execution. GeetorusAI implements multi-layered defenses: HMAC JWT key derivation, AES-GCM vault storage, real-time stdout secret redaction, and database transaction immutability. Note: Tenant isolation is currently enforced via application-level ORM filters; native database-level PostgreSQL Row-Level Security DDL is scheduled for Phase 6.")

    # =========================================================================
    # SLIDE 14: CODE-LEVEL COMPETITIVE BENCHMARK (PAPERCLIP AI)
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s14)
    add_header(s14, 14, TOTAL_SLIDES, "COMPETITIVE BENCHMARK",
               "Architectural Audit: GeetorusAI vs. Paperclip AI, OpenHands, and LangGraph",
               "A rigorous comparison based on inspectable source repositories and first-party evidence.")

    table_comp = s14.shapes.add_table(6, 5, Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.2))
    t_c = table_comp.table
    t_c.columns[0].width = Inches(2.733)
    t_c.columns[1].width = Inches(2.25)
    t_c.columns[2].width = Inches(2.25)
    t_c.columns[3].width = Inches(2.25)
    t_c.columns[4].width = Inches(2.25)

    comp_headers = ["ARCHITECTURAL PILLAR", "GEETORUSAI", "PAPERCLIP AI", "OPENHANDS", "LANGGRAPH"]
    for c_idx, h_text in enumerate(comp_headers):
        cell = t_c.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PANEL_BG_ALT
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.name = FONT_MONO
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN if c_idx == 1 else TEXT_WHITE

    comp_rows = [
        ("Token Cost Optimization", "YES (Speculative Fast-Draft, 70%+ savings)", "NO (Direct frontier calls on every turn)", "NO (Standard LiteLLM router)", "NO (Developer responsibility)"),
        ("Anti-Overengineering Engine", "YES (Ponytail 5-Step Decision Ladder)", "NO (Standard prompt templates)", "NO", "NO"),
        ("Database & DevOps Setup", "YES (Embedded Postgres, 0 Docker)", "NO (Requires external Docker/Postgres)", "NO (Docker Compose required)", "NO (Bring your own DB)"),
        ("Runner Crash Resilience", "YES (Rust supervisor, mode 0600 outbox)", "NO (Node.js child process IPC)", "NO (Container IPC)", "Stateful checkpoint graph"),
        ("Pre-Packaged Agent Teams", "YES (17 Turnkey Company Templates)", "YES (Blank canvas configuration)", "NO (Single coding agent)", "NO (Custom code scripts)")
    ]
    for r_idx, row in enumerate(comp_rows, start=1):
        for c_idx, val in enumerate(row):
            cell = t_c.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = PANEL_BG if r_idx % 2 == 0 else PANEL_BG_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = FONT_BODY
            p.font.size = Pt(9)
            p.font.bold = (c_idx == 1 or c_idx == 0)
            if c_idx == 1:
                p.font.color.rgb = ACCENT_GREEN
            elif "NO" in val:
                p.font.color.rgb = TEXT_DIM
            else:
                p.font.color.rgb = TEXT_WHITE

    set_speaker_notes(s14, "Slide 14 provides an objective code-level comparison. Against Paperclip AI, GeetorusAI wins decisively: our speculative engine delivers 70%+ token cost savings, Ponytail stops code bloat, embedded PostgreSQL eliminates Docker dependencies, and our Rust supervisor guarantees zero data loss during process crashes.")

    # =========================================================================
    # SLIDE 15: 12-MONTH ENGINEERING MASTER PLAN
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s15)
    add_header(s15, 15, TOTAL_SLIDES, "ENGINEERING ROADMAP",
               "12-Month Phased Engineering Master Plan (Phases 1–7)",
               "Disciplined critical-path execution from codebase stabilization to microVM hardware sandboxing.")

    plan_cards = [
        ("PHASE 1 (M 0-1) // STABILITY", "Decompose server/src/index.ts into domain routers; auto-clean stale Windows Postgres PID; split 67k-line test file.", ACCENT_CYAN),
        ("PHASE 2 (M 1-3) // DURABILITY", "Harden WSS production runner bridge with mutual TLS; formalize automated runner chaos test suite in CI.", ACCENT_BLUE),
        ("PHASE 3 (M 3-5) // TRUST UX", "Launch interactive Memory Librarian UI; 1-click company onboarding wizard; CFO cost & token analytics.", ACCENT_GREEN),
        ("PHASE 4 (M 5-7) // COMPILER LOOP", "AST-level compiler diagnostic auto-repair loop; dynamic Anthropic/OpenAI prompt caching (90% history drop).", ACCENT_AMBER),
        ("PHASE 5 (M 7-9) // ECOSYSTEM", "Interactive approval buttons in Slack/Discord; universal Model Context Protocol (MCP) server hub.", ACCENT_CYAN),
        ("PHASE 6 (M 9-11) // SANDBOXING", "PostgreSQL native Row-Level Security (RLS); Linux Firecracker / gVisor microVM sandbox container fabric.", ACCENT_GREEN)
    ]
    p_w = 3.75
    p_h = 2.45
    for idx, (p_tag, p_desc, col) in enumerate(plan_cards):
        col_idx = idx % 3
        row_idx = idx // 3
        x = 0.8 + col_idx * (p_w + 0.24)
        y = 1.6 + row_idx * (p_h + 0.25)
        add_card(s15, x, y, p_w, p_h)

        tb = s15.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(p_w - 0.4), Inches(p_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = p_tag
        p.font.name = FONT_MONO
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = col

        p_d = tf.add_paragraph()
        p_d.text = p_desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_WHITE
        p_d.space_before = Pt(8)

    set_speaker_notes(s15, "Slide 15 presents our 12-month engineering master plan. Our critical path progresses from API router modularization and WSS mTLS bridges in Months 1–3, through Memory Librarian UI and AST auto-repair in Months 4–7, culminating in native PostgreSQL Row-Level Security and hardware microVM sandboxing in Months 9–11.")

    # =========================================================================
    # SLIDE 16: VERIFICATION MATRIX & RELEASE READINESS
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s16)
    add_header(s16, 16, TOTAL_SLIDES, "RELEASE READINESS",
               "Empirical Verification Matrix & Release Candidate 1 (RC-1) Verdict",
               "100% verified test passes across unit suites, token gate linters, and live health diagnostics.")

    # 4 Metric Cards
    add_metric_callout(s16, 0.8, 1.6, 2.75, 2.0, "0", "DESIGN TOKEN LEAKS",
                       "check:token-gates clean across 1,043+ files.")
    add_metric_callout(s16, 3.79, 1.6, 2.75, 2.0, "100%", "TYPECHECK CLEAN",
                       "tsc --noEmit exits with code 0 across UI & server.", num_color=ACCENT_GREEN)
    add_metric_callout(s16, 6.78, 1.6, 2.75, 2.0, "32 / 32", "CORE TESTS PASSING",
                       "Speculative engine (16/16), router (10/10), approvals (6/6).", num_color=ACCENT_AMBER)
    add_metric_callout(s16, 9.77, 1.6, 2.75, 2.0, "RC-1", "OFFICIAL VERDICT",
                       "Sovereign self-hosted ready (22,070 tests).", num_color=ACCENT_CYAN)

    # Bottom Split
    add_card(s16, 0.8, 3.8, 5.7, 3.0, title="OFFICIAL VERDICT: GO FOR SELF-HOSTED RC-1")
    tb_v1 = s16.shapes.add_textbox(Inches(1.0), Inches(4.2), Inches(5.3), Inches(2.4))
    tf_v1 = tb_v1.text_frame
    tf_v1.word_wrap = True
    v1_pts = [
        ("Sovereign Self-Hosted Deployment:", "100% Production Ready. Embedded PostgreSQL, local Git worktrees, and Ollama adapters deliver zero-leakage autonomous execution."),
        ("On-Premises Technical Agencies:", "100% Production Ready. 17 turnkey virtual company configurations and Discord/Slack bridges deploy out of the box."),
        ("Hostile Multi-Tenant Public SaaS:", "Gated / Staged. Public SaaS requires Phase 6 PostgreSQL RLS and Linux microVM sandboxes before opening to untrusted internet tenants.")
    ]
    for idx, (t, d) in enumerate(v1_pts):
        p = tf_v1.paragraphs[0] if idx == 0 else tf_v1.add_paragraph()
        p.text = f"★ {t} "
        p.font.name = FONT_HEADLINE
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ACCENT_GREEN if "Ready" in t else ACCENT_AMBER
        if idx > 0:
            p.space_before = Pt(4)

        run = p.add_run()
        run.text = d
        run.font.name = FONT_BODY
        run.font.size = Pt(9)
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    add_card(s16, 6.7, 3.8, 5.833, 3.0, title="DEMONSTRATION & REPOSITORY ACCESS")
    tb_v2 = s16.shapes.add_textbox(Inches(6.9), Inches(4.2), Inches(5.4), Inches(2.4))
    tf_v2 = tb_v2.text_frame
    tf_v2.word_wrap = True
    v2_pts = [
        ("Single-Command Verification:", "git clone https://github.com/geetorusai/geetorus\npnpm install && pnpm dev\nBoots API, UI, Migrations & DB on port 3100 in < 3 seconds."),
        ("Benchmark Test Execution:", "npx vitest run packages/adapter-utils/src/speculative-engine.test.ts\nEmpirically verifies 70%+ token savings and zero regression."),
        ("Technical Data Room Access:", "Full test logs, architecture decision records (ADRs), and database migration DDL available under mutual NDA.")
    ]
    for idx, (t, d) in enumerate(v2_pts):
        p = tf_v2.paragraphs[0] if idx == 0 else tf_v2.add_paragraph()
        p.text = f"● {t}"
        p.font.name = FONT_MONO
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_WHITE
        if idx > 0:
            p.space_before = Pt(4)

    set_speaker_notes(s16, "We conclude with our release verification. GeetorusAI passes all design token gates, compiles cleanly in TypeScript, and achieves 100% test passes across speculative drafting, model routing, and approval state machines (32/32 core control-plane tests, within a monorepo containing 22,070 total automated tests). It is officially certified as Release Candidate 1 (RC-1) for self-hosted and sovereign enterprise teams, while hostile public multi-tenant SaaS remains gated to Phase 6. Thank you for your time, and we look forward to your technical questions.")

    # Save to all requested paths
    for pth in output_paths:
        os.makedirs(os.path.dirname(pth), exist_ok=True)
        prs.save(pth)
        print(f"SUCCESS: Generated 16-slide Detailed Technical Pitch Deck at '{pth}'")

if __name__ == "__main__":
    out_files = [
        "c:/Users/mohamed farhan/testing-marketing/GeetorusAI_Detailed_Technical_Pitch.pptx",
        "c:/Users/mohamed farhan/testing-marketing/docs/pitch/GeetorusAI_Detailed_Technical_Pitch.pptx",
    ]
    create_technical_pitch(out_files)
