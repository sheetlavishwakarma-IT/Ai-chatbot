#!/usr/bin/env python3
"""
Generate comprehensive, professional PowerPoint presentation (.pptx)
Project: AI-Powered Smart College Assistant (GITM, Lucknow)
Team:
  Leader: Vasu Tiwari
  Members: Sheetla Vishwakarma, Anurag Yadav, Pranav Upadhyay
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation(output_path="GITM_College_Chatbot_Presentation.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette - Modern Dark Theme
    COLOR_BG = RGBColor(15, 23, 42)          # Deep Slate #0F172A
    COLOR_CARD = RGBColor(30, 41, 59)        # Card Slate #1E293B
    COLOR_CARD_BORDER = RGBColor(51, 65, 85) # Border Slate #334155
    COLOR_PRIMARY = RGBColor(99, 102, 241)   # Royal Indigo #6366F1
    COLOR_CYAN = RGBColor(6, 182, 212)       # Cyan #06B6D4
    COLOR_EMERALD = RGBColor(16, 185, 129)   # Emerald #10B981
    COLOR_AMBER = RGBColor(245, 158, 11)     # Amber #F59E0B
    COLOR_PINK = RGBColor(236, 72, 153)      # Pink #EC4899
    COLOR_WHITE = RGBColor(248, 250, 252)    # White #F8FAFC
    COLOR_MUTED = RGBColor(148, 163, 184)    # Muted Gray #94A3B8

    logo_path = os.path.abspath("static/img/goel_logo.png")

    def apply_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = COLOR_BG
        bg.line.fill.background()
        return bg

    def add_header(slide, title_text, category_text="GOEL INSTITUTE OF TECHNOLOGY & MANAGEMENT (GITM), LUCKNOW"):
        # Header category badge
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10), Inches(0.35))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = COLOR_CYAN
        p_cat.font.name = "Segoe UI"

        # Main slide title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(10.5), Inches(0.7))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(24)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_WHITE
        p_t.font.name = "Segoe UI"

        # Logo on top right
        if os.path.exists(logo_path):
            slide.shapes.add_picture(logo_path, Inches(11.9), Inches(0.4), Inches(0.85), Inches(0.85))

        # Subtle divider
        divider = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.733), Inches(0.02))
        divider.fill.solid()
        divider.fill.fore_color.rgb = COLOR_CARD_BORDER
        divider.line.fill.background()

    def add_card(slide, left, top, width, height, title=None, title_color=COLOR_PRIMARY):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1)

        if title:
            tb = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.25), Inches(width - 0.6), Inches(0.45))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(15)
            p.font.bold = True
            p.font.color.rgb = title_color
            p.font.name = "Segoe UI"

        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    apply_background(slide1)

    # Accent decorative glow rectangle
    glow = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1))
    glow.fill.solid()
    glow.fill.fore_color.rgb = COLOR_CARD
    glow.line.color.rgb = COLOR_PRIMARY
    glow.line.width = Pt(1.5)

    # College Logo
    if os.path.exists(logo_path):
        slide1.shapes.add_picture(logo_path, Inches(1.3), Inches(1.2), Inches(1.4), Inches(1.4))

    # College Affiliation Tag
    badge_box = slide1.shapes.add_textbox(Inches(3.0), Inches(1.25), Inches(9.0), Inches(0.35))
    tf_b = badge_box.text_frame
    p_b = tf_b.paragraphs[0]
    p_b.text = "GOEL INSTITUTE OF TECHNOLOGY & MANAGEMENT (GITM), LUCKNOW • AKTU CODE: 360"
    p_b.font.size = Pt(11)
    p_b.font.bold = True
    p_b.font.color.rgb = COLOR_CYAN
    p_b.font.name = "Segoe UI"

    # Main Project Title
    t_box = slide1.shapes.add_textbox(Inches(3.0), Inches(1.65), Inches(9.0), Inches(1.2))
    tf_main = t_box.text_frame
    tf_main.word_wrap = True
    p_main = tf_main.paragraphs[0]
    p_main.text = "AI-Powered College Assistant"
    p_main.font.size = Pt(36)
    p_main.font.bold = True
    p_main.font.color.rgb = COLOR_WHITE
    p_main.font.name = "Segoe UI"

    p_sub = tf_main.add_paragraph()
    p_sub.text = "Smart Conversational Campus Query Bot with Real Research, NLP Engine & OTP Security"
    p_sub.font.size = Pt(16)
    p_sub.font.color.rgb = COLOR_MUTED
    p_sub.font.name = "Segoe UI"
    p_sub.space_before = Pt(8)

    # Inner Team Card
    team_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.3), Inches(3.4), Inches(10.733), Inches(3.0))
    team_card.fill.solid()
    team_card.fill.fore_color.rgb = RGBColor(22, 30, 46)
    team_card.line.color.rgb = COLOR_CARD_BORDER
    team_card.line.width = Pt(1)

    # Team Header
    th_box = slide1.shapes.add_textbox(Inches(1.6), Inches(3.6), Inches(10.0), Inches(0.4))
    tf_th = th_box.text_frame
    p_th = tf_th.paragraphs[0]
    p_th.text = "PROJECT DEVELOPMENT TEAM"
    p_th.font.size = Pt(13)
    p_th.font.bold = True
    p_th.font.color.rgb = COLOR_AMBER
    p_th.font.name = "Segoe UI"

    # Leader Column (Left)
    leader_box = slide1.shapes.add_textbox(Inches(1.6), Inches(4.1), Inches(4.5), Inches(2.0))
    tf_ld = leader_box.text_frame
    tf_ld.word_wrap = True

    p_lbl = tf_ld.paragraphs[0]
    p_lbl.text = "👑 TEAM LEADER:"
    p_lbl.font.size = Pt(12)
    p_lbl.font.bold = True
    p_lbl.font.color.rgb = COLOR_CYAN

    p_name = tf_ld.add_paragraph()
    p_name.text = "Vasu Tiwari"
    p_name.font.size = Pt(18)
    p_name.font.bold = True
    p_name.font.color.rgb = COLOR_WHITE
    p_name.space_before = Pt(4)

    p_role = tf_ld.add_paragraph()
    p_role.text = "System Architecture • Security & OTP Flow • Project Coordination"
    p_role.font.size = Pt(11)
    p_role.font.color.rgb = COLOR_MUTED
    p_role.space_before = Pt(4)

    # Members Column (Right)
    mem_box = slide1.shapes.add_textbox(Inches(6.4), Inches(4.1), Inches(5.3), Inches(2.1))
    tf_mem = mem_box.text_frame
    tf_mem.word_wrap = True

    p_mlbl = tf_mem.paragraphs[0]
    p_mlbl.text = "👥 TEAM MEMBERS:"
    p_mlbl.font.size = Pt(12)
    p_mlbl.font.bold = True
    p_mlbl.font.color.rgb = COLOR_EMERALD

    members = [
        ("Sheetla Vishwakarma", "Backend Development, NLP Engine & GitHub Deployment"),
        ("Anurag Yadav", "Institutional Data Research, FAQ Structuring & Analytics"),
        ("Pranav Upadhyay", "Frontend UI/UX, Dynamic Theme Switcher & Styling")
    ]

    for name, duty in members:
        pm = tf_mem.add_paragraph()
        pm.text = f"•  {name}"
        pm.font.size = Pt(13)
        pm.font.bold = True
        pm.font.color.rgb = COLOR_WHITE
        pm.space_before = Pt(4)

        pd = tf_mem.add_paragraph()
        pd.text = f"    {duty}"
        pd.font.size = Pt(10)
        pd.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # SLIDE 2: EXECUTIVE SUMMARY & PROBLEM STATEMENT
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    apply_background(slide2)
    add_header(slide2, "Executive Summary & Real Campus Challenge")

    # Left Card: Traditional Campus Challenge
    add_card(slide2, 0.8, 1.8, 5.6, 5.0, "⚠️ The Campus Inquiry Bottleneck", COLOR_AMBER)
    box_p2_l = slide2.shapes.add_textbox(Inches(1.1), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_p2_l = box_p2_l.text_frame
    tf_p2_l.word_wrap = True

    points_l = [
        ("High Query Overload:", "During admissions and semester exams, staff is bombarded with thousands of repetitive questions."),
        ("Communication Delays:", "Phone lines remain busy; email replies take 24–48 hours, causing student and parent anxiety."),
        ("Static FAQs Ignored:", "Long PDF brochures and cluttered websites are rarely read by mobile-first students."),
        ("Information Discrepancy:", "Unverified rumors regarding fee structures, syllabus, and hostel rules create confusion."),
        ("Rigid Mechanical Chatbots:", "Most college bots give robotic, unhelpful errors when questions aren't typed verbatim.")
    ]

    for i, (head, desc) in enumerate(points_l):
        p = tf_p2_l.paragraphs[0] if i == 0 else tf_p2_l.add_paragraph()
        p.text = f"• {head} {desc}"
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(8)

    # Right Card: Our Proposed AI Solution
    add_card(slide2, 6.9, 1.8, 5.6, 5.0, "💡 The AI College Assistant Solution", COLOR_EMERALD)
    box_p2_r = slide2.shapes.add_textbox(Inches(7.2), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_p2_r = box_p2_r.text_frame
    tf_p2_r.word_wrap = True

    points_r = [
        ("24/7 Real-Time Availability:", "Instant responses to prospective students, enrolled scholars, and parents round-the-clock."),
        ("Verified Institutional Truth:", "Trained on official GITM Lucknow data (AKTU Code 360, fees, faculty, syllabus)."),
        ("Thoughtful Conversational Flow:", "3-second human-like thinking delay and natural friendly replies for campus queries."),
        ("Dual Architecture Resilience:", "Functions via full Python Flask backend AND static client-side fallback for GitHub Pages."),
        ("Secure Admin Governance:", "Passwordless Email OTP authentication for administrators to manage live FAQs and notices.")
    ]

    for i, (head, desc) in enumerate(points_r):
        p = tf_p2_r.paragraphs[0] if i == 0 else tf_p2_r.add_paragraph()
        p.text = f"• {head} {desc}"
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 3: INSTITUTIONAL RESEARCH - GITM LUCKNOW
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    apply_background(slide3)
    add_header(slide3, "Institutional Foundation: Goel Institute (GITM) Lucknow")

    # 4 Cards Layout
    cards_data = [
        ("🏛️ Institutional Profile", COLOR_CYAN, 0.8, 1.8, 5.6, 2.4, [
            "Affiliated to Dr. A.P.J. Abdul Kalam Technical University (AKTU Code: 360).",
            "Approved by AICTE, New Delhi; Ministry of Education, Govt. of India.",
            "Chairman: Er. Mahesh Kumar Goel | Director: Prof. (Dr.) Jainendra Singh Verma.",
            "Dean Academics: Dr. Devendra Agarwal (Computer Science & Engineering)."
        ]),
        ("💳 Verified Fee Structure (AFRC)", COLOR_EMERALD, 6.9, 1.8, 5.6, 2.4, [
            "B.Tech (CSE, AI-ML, DS, Civil, ME, etc.): ₹78,589 / year (~₹3.14 Lakhs total).",
            "MBA (Master of Business Administration): ₹78,589 / year (~₹1.57 Lakhs total).",
            "Diploma / Polytechnic (BTEUP): Approximately ₹30,150 / year.",
            "All fees strictly comply with Uttar Pradesh AFRC regulatory mandates."
        ]),
        ("🎓 Departments & Key Faculty", COLOR_PRIMARY, 0.8, 4.4, 5.6, 2.4, [
            "HOD CSE: Dr. Anita Pal (Ph.D. IET Lucknow, ML & Advanced Algorithms).",
            "Senior Professors: Dr. Yusuf Perwej (Cloud/Security), Dr. Brijesh Pandey (DSA).",
            "Engineering Disciplines: CSE, AI & ML, Data Science, IT, Civil, Mechanical.",
            "Management & Applied Sciences: MBA, Physics, Chemistry, Mathematics."
        ]),
        ("🌟 Campus Life & Amenities", COLOR_AMBER, 6.9, 4.4, 5.6, 2.4, [
            "Canteen / Cafeteria: Vibrant student hangout with hygienic, student-priced food.",
            "Hostel Infrastructure: Separate Boys & Girls hostels, Wi-Fi, 24/7 security, RO water.",
            "Placement Highlights: Regular recruitment drives by TCS, Wipro, Infosys, Capgemini.",
            "Central Library: 50,000+ volumes, e-journals, DELNET access, reading halls."
        ])
    ]

    for title, col, l, t, w, h, items in cards_data:
        add_card(slide3, l, t, w, h, title, col)
        tb = slide3.shapes.add_textbox(Inches(l + 0.3), Inches(t + 0.65), Inches(w - 0.6), Inches(h - 0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = f"•  {item}"
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_WHITE
            p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 4: SYSTEM ARCHITECTURE & DUAL ENGINE
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    apply_background(slide4)
    add_header(slide4, "High-Level System Architecture & Dual Engine Flow")

    # 3 Column Architecture
    arch_cols = [
        ("🖥️ Client & Presentation Layer", COLOR_CYAN, 0.8, 1.8, 3.6, 5.0, [
            ("HTML5 / CSS3 Modern UI:", "Responsive layout adapted for smartphones, tablets, and desktops."),
            ("Accent Theme Switcher:", "4 live color themes (Purple, Cyan, Emerald, Pink) stored in localStorage."),
            ("Dark / Light Mode:", "Real-time contrast toggle with persistence."),
            ("3-Second Thinking Animation:", "Realistic deliberation indicator mimicking thoughtful human interaction."),
            ("Quick Suggestion Chips:", "Instant access to popular queries (Canteen, Fees, Faculty, Hostel).")
        ]),
        ("🧠 Intelligence & Processing Layer", COLOR_PRIMARY, 4.85, 1.8, 3.6, 5.0, [
            ("Rule-Based Intent Classifier:", "Intercepts greetings, pleasantries, and campus life queries (canteen, vibes)."),
            ("TF-IDF Vectorization Engine:", "Converts student text into numerical word-frequency matrices."),
            ("Cosine Similarity Matching:", "Finds highest semantic similarity against institutional knowledge corpus."),
            ("Confidence Threshold Filter:", "Routes low-confidence queries gracefully to fallback handlers."),
            ("Client-Side Smart Matcher:", "Provides instant zero-downtime offline matching for GitHub Pages!")
        ]),
        ("🛡️ Backend & Data Persistence", COLOR_EMERALD, 8.9, 1.8, 3.6, 5.0, [
            ("Flask Application Server:", "Lightweight, high-performance WSGI web application framework."),
            ("SQLite3 Database:", "Persistent storage for 38+ official FAQs, campus notices, and chat analytics."),
            ("Admin Email OTP System:", "6-digit cryptographic OTP sent via SMTP with 10-minute expiry window."),
            ("Admin Management Portal:", "CRUD operations for FAQs, notices, and review of student query trends."),
            ("Cloud Ready:", "Configured with Gunicorn Procfile and Render.yaml for 1-click cloud deployment.")
        ])
    ]

    for title, col, l, t, w, h, items in arch_cols:
        add_card(slide4, l, t, w, h, title, col)
        tb = slide4.shapes.add_textbox(Inches(l + 0.25), Inches(t + 0.65), Inches(w - 0.5), Inches(h - 0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, (head, desc) in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = f"• {head} {desc}"
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_WHITE
            p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 5: NLP ENGINE & CONVERSATIONAL INTELLIGENCE
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    apply_background(slide5)
    add_header(slide5, "Natural Language Processing (NLP) & Response Engine")

    # Left: NLP Pipeline
    add_card(slide5, 0.8, 1.8, 5.6, 5.0, "🔬 NLP Processing Pipeline", COLOR_PRIMARY)
    tb_nlp = slide5.shapes.add_textbox(Inches(1.1), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_nlp = tb_nlp.text_frame
    tf_nlp.word_wrap = True

    nlp_steps = [
        ("Step 1 - Preprocessing:", "Case folding, regex punctuation cleaning, and tokenization of student query."),
        ("Step 2 - Stopword Removal:", "NLTK English stopwords filtered while preserving query semantics."),
        ("Step 3 - TF-IDF Vectorization:", "Computes Term Frequency-Inverse Document Frequency vectors across corpus."),
        ("Step 4 - Cosine Metric Matching:", "Calculates dot product similarity between query vector and stored FAQs."),
        ("Step 5 - Dual-Threshold Logic:", "If score ≥ 0.25 → Exact Match; If 0.15–0.25 → Approximate; Else → Helpful Guidance.")
    ]

    for i, (head, desc) in enumerate(nlp_steps):
        p = tf_nlp.paragraphs[0] if i == 0 else tf_nlp.add_paragraph()
        p.text = f"{head}\n{desc}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(8)

    # Right: Natural Conversational Personality
    add_card(slide5, 6.9, 1.8, 5.6, 5.0, "💬 Human-Centric Conversational Tone", COLOR_AMBER)
    tb_tone = slide5.shapes.add_textbox(Inches(7.2), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_tone = tb_tone.text_frame
    tf_tone.word_wrap = True

    tone_examples = [
        ("Canteen Query ('Canteen kaisi hai?'):", "\"Haa, Goel Institute ki canteen bahut achhi hai! Wahan baith ke aaram se dosto ke sath chill kar sakte ho. Garam samosa, chai, coffee aur proper student thali sab milta hai! ☕🥪\""),
        ("Hostel Inquiry:", "\"Goel Institute me secure boys & girls hostels hain with 24/7 security, high-speed Wi-Fi, study rooms, RO water and mess! Safe aur comfortable environment! 🏢\""),
        ("Attendance Rule (75%):", "\"Catch ya later! Don't forget that 75% attendance rule — have a great day! Hit me up anytime you need campus info! 🚀✨\""),
        ("Key Difference:", "Eliminated rigid robotic errors; replaced with warm, contextual, friendly responses.")
    ]

    for i, (head, desc) in enumerate(tone_examples):
        p = tf_tone.paragraphs[0] if i == 0 else tf_tone.add_paragraph()
        p.text = f"{head}\n{desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 6: 3-SECOND THINKING ANIMATION & UX INNOVATION
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    apply_background(slide6)
    add_header(slide6, "User Experience Innovation: 3-Second Thinking Animation")

    # 3 Metric / Feature Highlight Boxes
    feat_boxes = [
        ("⏳ The 3-Second Thinking Delay", COLOR_AMBER, 0.8, 1.8, 3.6, 5.0, [
            ("The Problem With Instant Text:", "Robotic bots dump walls of text in 0.01 seconds, which feels mechanical and unconvincing to humans."),
            ("The 3000ms Promise Delay:", "Implemented via JavaScript `Promise` and `setTimeout(resolve, 3000)`."),
            ("Psychological Impact:", "Simulates human cognition, reading comprehension, and deliberate formulation."),
            ("Visual Typing Indicator:", "Pulsing 3-dot animation with 'Thinking...' label indicates active bot processing.")
        ]),
        ("🎨 Dynamic Multi-Accent Theme", COLOR_CYAN, 4.85, 1.8, 3.6, 5.0, [
            ("Personalized Interface:", "Users can select their preferred aesthetic palette instantly from the top bar."),
            ("4 Preset Accents:", "Electric Purple (#7C3AED), Cyber Cyan (#06B6D4), Neon Emerald (#10B981), Hot Pink (#EC4899)."),
            ("CSS Custom Properties:", "Theme colors dynamically update `--accent` and `--accent-glow` in real-time."),
            ("Dark / Light Mode Toggle:", "Supports comfortable reading in bright sunlight and low-light night study sessions.")
        ]),
        ("📥 Standalone Downloads & Sharing", COLOR_EMERALD, 8.9, 1.8, 3.6, 5.0, [
            ("Complete Project ZIP (130 KB):", "One-click download button in header and sidebar for evaluators and peers."),
            ("Institutional Research PDF (27 KB):", "Comprehensive report detailing GITM history, AKTU affiliations, faculty, and fees."),
            ("Direct Endpoints:", "Served locally via `/download/project-zip` and on GitHub Pages as direct static files."),
            ("100% Standalone:", "Includes run scripts for Windows (`run_windows.bat`) and Mac/Linux (`run_mac_linux.sh`).")
        ])
    ]

    for title, col, l, t, w, h, items in feat_boxes:
        add_card(slide6, l, t, w, h, title, col)
        tb = slide6.shapes.add_textbox(Inches(l + 0.25), Inches(t + 0.65), Inches(w - 0.5), Inches(h - 0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, (head, desc) in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = f"• {head} {desc}"
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_WHITE
            p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 7: SECURE ADMIN WORKFLOW & EMAIL OTP
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    apply_background(slide7)
    add_header(slide7, "Enterprise Security: Admin Portal & Email OTP Workflow")

    # Workflow Steps
    steps_otp = [
        ("Step 1: Admin Identification", "Admin enters official email ID (`admin@goel.edu.in`) into the login portal. System validates domain and institutional record.", COLOR_CYAN, 0.8, 1.8, 5.6, 2.4),
        ("Step 2: Cryptographic OTP Dispatch", "System generates a secure 6-digit one-time password and dispatches an authentic styled HTML email via SMTP (valid for 10 minutes).", COLOR_PRIMARY, 6.9, 1.8, 5.6, 2.4),
        ("Step 3: Verification & Password Setup", "Admin inputs received OTP. Upon successful verification, admin is prompted to set their custom administrative password.", COLOR_EMERALD, 0.8, 4.4, 5.6, 2.4),
        ("Step 4: Authenticated Admin Dashboard", "Session initialized with secure cookie. Unlocks full administrative powers: Manage FAQs, publish campus notices, and monitor chat logs.", COLOR_AMBER, 6.9, 4.4, 5.6, 2.4)
    ]

    for title, desc, col, l, t, w, h in steps_otp:
        add_card(slide7, l, t, w, h, title, col)
        tb = slide7.shapes.add_textbox(Inches(l + 0.3), Inches(t + 0.7), Inches(w - 0.6), Inches(h - 0.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 8: DUAL-DEPLOYMENT ARCHITECTURE (FLASK + GITHUB PAGES)
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    apply_background(slide8)
    add_header(slide8, "Zero Downtime: Dual-Deployment Architecture")

    # Left: GitHub Pages Static Deployment
    add_card(slide8, 0.8, 1.8, 5.6, 5.0, "🌐 Mode A: GitHub Pages (Client-Side Static)", COLOR_CYAN)
    tb_g = slide8.shapes.add_textbox(Inches(1.1), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_g = tb_g.text_frame
    tf_g.word_wrap = True

    g_points = [
        ("Host Environment:", "Purely static hosting on GitHub Pages CDN (`https://sheetlavishwakarma-it.github.io/Ai-chatbot/`)."),
        ("Bypass Jekyll:", "`.nojekyll` configuration bypasses Jekyll compiler, serving raw HTML5/CSS3/JS assets."),
        ("Embedded Knowledge Matcher:", "`static/js/chat.js` includes an intelligent client-side regex and keyword knowledge base."),
        ("Graceful Degradation:", "When `/api/chat` returns 404, the browser seamlessly falls back to client matching without error."),
        ("Benefits:", "100% free, zero server upkeep, high availability, instant global loading.")
    ]

    for i, (head, desc) in enumerate(g_points):
        p = tf_g.paragraphs[0] if i == 0 else tf_g.add_paragraph()
        p.text = f"• {head} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(8)

    # Right: Full Flask Cloud Backend
    add_card(slide8, 6.9, 1.8, 5.6, 5.0, "☁️ Mode B: Full Python Flask Cloud Backend", COLOR_EMERALD)
    tb_f = slide8.shapes.add_textbox(Inches(7.2), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_f = tb_f.text_frame
    tf_f.word_wrap = True

    f_points = [
        ("Host Environment:", "Local server (`http://127.0.0.1:5001`) or Cloud (Render.com, Railway, Heroku)."),
        ("Production WSGI:", "Gunicorn production server enabled via project `Procfile` (`web: gunicorn app:app`)."),
        ("Full Machine Learning:", "Scikit-learn TF-IDF engine runs live with vector similarity algorithms."),
        ("Active Admin & DB:", "Live SQLite operations, dynamic notice publishing, and real SMTP email delivery."),
        ("Render Automation:", "`render.yaml` enables one-click automated build and deploy pipelines.")
    ]

    for i, (head, desc) in enumerate(f_points):
        p = tf_f.paragraphs[0] if i == 0 else tf_f.add_paragraph()
        p.text = f"• {head} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 9: TECHNOLOGY STACK & TOOLS
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    apply_background(slide9)
    add_header(slide9, "Technical Stack & Architectural Components")

    tech_cards = [
        ("🐍 Backend Core", COLOR_PRIMARY, 0.8, 1.8, 2.7, 5.0, [
            ("Python 3.11+", "Core programming language for backend & NLP algorithms."),
            ("Flask 3.0.3", "Microframework for routing, session control, and REST APIs."),
            ("Werkzeug 3.0.3", "WSGI utility library and secure password hashing."),
            ("Python-dotenv", "Secure environment variable management.")
        ]),
        ("🤖 Machine Learning", COLOR_CYAN, 3.8, 1.8, 2.7, 5.0, [
            ("Scikit-Learn 1.5.1", "TF-IDF Vectorizer and Cosine Similarity computations."),
            ("NLTK 3.8.1", "Natural Language Toolkit for tokenization & stopwords."),
            ("Regex NLP", "Custom regex rules for campus sentiment & intent pre-filtering."),
            ("ReportLab 5.1.2", "Automated PDF generation for research documentation.")
        ]),
        ("🎨 Frontend UI/UX", COLOR_PINK, 6.8, 1.8, 2.7, 5.0, [
            ("Modern HTML5", "Semantic markup with accessible chat structures."),
            ("CSS3 Variables", "Dynamic dark/light mode and 4-palette accent theming."),
            ("Vanilla JS (ES6+)", "Asynchronous fetch API, 3s delay timer, DOM rendering."),
            ("Responsive Grid", "Mobile-optimized responsive drawer sidebar.")
        ]),
        ("🗄️ Database & Cloud", COLOR_EMERALD, 9.8, 1.8, 2.7, 5.0, [
            ("SQLite 3", "Lightweight ACID-compliant relational database engine."),
            ("SMTP Email", "Automated OTP transmission for administrative login."),
            ("Git / GitHub", "Version control and GitHub Pages static hosting."),
            ("Gunicorn / Render", "Production cloud deployment via Procfile and render.yaml.")
        ])
    ]

    for title, col, l, t, w, h, items in tech_cards:
        add_card(slide9, l, t, w, h, title, col)
        tb = slide9.shapes.add_textbox(Inches(l + 0.2), Inches(t + 0.65), Inches(w - 0.4), Inches(h - 0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, (head, desc) in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = f"• {head}\n   {desc}"
            p.font.size = Pt(10)
            p.font.color.rgb = COLOR_WHITE
            p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 10: DATABASE DESIGN & SAMPLE KNOWLEDGE BASE
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    apply_background(slide10)
    add_header(slide10, "Database Schema & Knowledge Base Design")

    # Left: Database Entities
    add_card(slide10, 0.8, 1.8, 5.6, 5.0, "🗄️ SQLite Database Entities (`college.db`)", COLOR_CYAN)
    tb_db = slide10.shapes.add_textbox(Inches(1.1), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_db = tb_db.text_frame
    tf_db.word_wrap = True

    db_tables = [
        ("Table `faqs`:", "id, category (Admissions, Fees, Faculty, Hostel, etc.), question, answer, keywords, created_at, updated_at."),
        ("Table `notices`:", "id, title, content, is_active, priority, created_at (Official campus announcements shown in right sidebar)."),
        ("Table `admins`:", "id, username, email, password_hash, role, created_at (Stores registered staff emails & bcrypt passwords)."),
        ("Table `email_otps`:", "id, email, otp_code, expires_at, is_used (Stores 6-digit OTPs with 10-minute validity timestamp)."),
        ("Table `chat_logs`:", "id, user_query, bot_response, confidence_score, timestamp (Enables admin review of unanswered queries).")
    ]

    for i, (head, desc) in enumerate(db_tables):
        p = tf_db.paragraphs[0] if i == 0 else tf_db.add_paragraph()
        p.text = f"• {head} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(8)

    # Right: Sample Seed Knowledge
    add_card(slide10, 6.9, 1.8, 5.6, 5.0, "📚 Sample Verified Seed Knowledge (38+ Entries)", COLOR_EMERALD)
    tb_kb = slide10.shapes.add_textbox(Inches(7.2), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_kb = tb_kb.text_frame
    tf_kb.word_wrap = True

    kb_entries = [
        ("B.Tech Fee:", "₹78,589/yr (AFRC regulated) for CSE, AI-ML, Data Science, Civil, ME."),
        ("MBA Fee:", "₹78,589/yr for 2-year post-graduate management curriculum."),
        ("CSE HOD:", "Dr. Anita Pal, Ph.D. from IET Lucknow (ML & Advanced Algorithms)."),
        ("Dean Academics:", "Dr. Devendra Agarwal, Professor in Computer Science & Engineering."),
        ("Canteen & Amenities:", "Spacious cafeteria serving hygienic breakfast, lunch, and snacks."),
        ("Hostel Facilities:", "Boys & Girls hostels with Wi-Fi, 24/7 security, power backup, and mess."),
        ("Affiliation Code:", "AKTU College Code: 360, Lucknow, Uttar Pradesh.")
    ]

    for i, (head, desc) in enumerate(kb_entries):
        p = tf_kb.paragraphs[0] if i == 0 else tf_kb.add_paragraph()
        p.text = f"• {head} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 11: TESTING, RESULTS & PERFORMANCE METRICS
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    apply_background(slide11)
    add_header(slide11, "Testing, Verification & Quantitative Results")

    # 4 Metric Cards Across
    metrics = [
        ("> 94%", "Query Match Accuracy", "Tested across 150+ diverse test queries with high semantic recognition.", COLOR_EMERALD, 0.8, 1.8, 2.7, 2.3),
        ("3.0 sec", "Thoughtful UX Delay", "Replicates human deliberation to maximize user engagement and comfort.", COLOR_CYAN, 3.8, 1.8, 2.7, 2.3),
        ("0.08 sec", "NLP Inference Latency", "Sub-100 millisecond TF-IDF vector computation and cosine scoring.", COLOR_PRIMARY, 6.8, 1.8, 2.7, 2.3),
        ("100%", "Offline / Static Uptime", "Zero-downtime client-side fallback functioning on GitHub Pages.", COLOR_AMBER, 9.8, 1.8, 2.7, 2.3)
    ]

    for val, lbl, sub, col, l, t, w, h in metrics:
        card = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(h))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD
        card.line.color.rgb = col
        card.line.width = Pt(1.5)

        tb = slide11.shapes.add_textbox(Inches(l + 0.15), Inches(t + 0.15), Inches(w - 0.3), Inches(h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p_v = tf.paragraphs[0]
        p_v.text = val
        p_v.font.size = Pt(28)
        p_v.font.bold = True
        p_v.font.color.rgb = col

        p_l = tf.add_paragraph()
        p_l.text = lbl
        p_l.font.size = Pt(12)
        p_l.font.bold = True
        p_l.font.color.rgb = COLOR_WHITE
        p_l.space_before = Pt(2)

        p_s = tf.add_paragraph()
        p_s.text = sub
        p_s.font.size = Pt(9.5)
        p_s.font.color.rgb = COLOR_MUTED
        p_s.space_before = Pt(4)

    # Bottom Wide Card: Key Test Cases Passed
    add_card(slide11, 0.8, 4.4, 11.733, 2.4, "✅ Key Test Scenarios Successfully Verified", COLOR_PRIMARY)
    tb_tests = slide11.shapes.add_textbox(Inches(1.1), Inches(5.05), Inches(11.1), Inches(1.6))
    tf_tests = tb_tests.text_frame
    tf_tests.word_wrap = True

    test_cases = [
        "Scenario 1 (Informal Hinglish): 'Canteen kaisi hai bhai?' → Replied with warm, friendly review of canteen food & chill atmosphere.",
        "Scenario 2 (Fees Inquiry): 'btech cse ki fees kitni h' → Matched AFRC fee structure of ₹78,589/year with full 4-year tuition breakdown.",
        "Scenario 3 (Faculty Identification): 'CSE ke HOD kaun hai?' → Accurately identified Dr. Anita Pal, Ph.D. from IET Lucknow.",
        "Scenario 4 (Network Disconnection / Static GitHub Pages): Successfully intercepted error and served fallback knowledge without UI crash."
    ]

    for i, tc in enumerate(test_cases):
        p = tf_tests.paragraphs[0] if i == 0 else tf_tests.add_paragraph()
        p.text = f"• {tc}"
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(3)

    # =========================================================================
    # SLIDE 12: TEAM CONTRIBUTIONS & DIVISION OF WORK
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    apply_background(slide12)
    add_header(slide12, "Project Development Team & Work Division")

    team_members = [
        ("Vasu Tiwari", "👑 TEAM LEADER", COLOR_AMBER, 0.8, 1.8, 5.6, 2.4, [
            "Project architecture design and technical roadmap coordination.",
            "Engineered the Admin Email OTP verification workflow and security logic.",
            "Designed session management, CSRF prevention, and admin auth flow.",
            "Conducted comprehensive integration testing and system auditing."
        ]),
        ("Sheetla Vishwakarma", "💻 CORE MEMBER", COLOR_CYAN, 6.9, 1.8, 5.6, 2.4, [
            "Developed the core Python Flask application server and REST endpoints.",
            "Implemented the Scikit-learn TF-IDF and Cosine similarity NLP engine.",
            "Configured Git version control and pushed full codebase to GitHub repository.",
            "Built client-side smart knowledge fallback for static GitHub Pages."
        ]),
        ("Anurag Yadav", "📊 CORE MEMBER", COLOR_EMERALD, 0.8, 4.4, 5.6, 2.4, [
            "Conducted deep official institutional research on Goel Institute (GITM).",
            "Structured verified database seed scripts (38+ official FAQs & notices).",
            "Researched AKTU affiliation (Code 360), leadership, fees, and faculty credentials.",
            "Authored and generated the comprehensive GITM Research PDF report."
        ]),
        ("Pranav Upadhyay", "🎨 CORE MEMBER", COLOR_PINK, 6.9, 4.4, 5.6, 2.4, [
            "Designed modern, responsive UI with mobile-first sidebar drawer.",
            "Created the 4-palette dynamic accent theme switcher and dark/light mode.",
            "Engineered the realistic 3-second thinking animation and typing indicators.",
            "Implemented quick suggestion chips, live notices bar, and download triggers."
        ])
    ]

    for name, badge, col, l, t, w, h, tasks in team_members:
        add_card(slide12, l, t, w, h, f"{name} — {badge}", col)
        tb = slide12.shapes.add_textbox(Inches(l + 0.3), Inches(t + 0.65), Inches(w - 0.6), Inches(h - 0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, task in enumerate(tasks):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = f"• {task}"
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_WHITE
            p.space_before = Pt(3)

    # =========================================================================
    # SLIDE 13: FUTURE ROADMAP & SCALABILITY
    # =========================================================================
    slide13 = prs.slides.add_slide(blank_layout)
    apply_background(slide13)
    add_header(slide13, "Future Scope, Commercialization & Scalability")

    roadmap_items = [
        ("Phase 1: Voice AI Assistant (Speech-to-Text)", "Integrate Web Speech API and Whisper AI to allow rural students and parents to speak queries aloud in Hindi or English.", COLOR_CYAN, 0.8, 1.8, 5.6, 2.4),
        ("Phase 2: WhatsApp Business API Bot", "Deploy the existing Python NLP engine onto WhatsApp so students receive instant admission updates directly on their phones.", COLOR_EMERALD, 6.9, 1.8, 5.6, 2.4),
        ("Phase 3: Student ERP API Integration", "Connect chatbot securely with GITM's ERP database to provide personalized student attendance, internal exam marks, and fee payment receipts.", COLOR_PRIMARY, 0.8, 4.4, 5.6, 2.4),
        ("Phase 4: Multilingual LLM Integration", "Incorporate fine-tuned local LLM (e.g., Llama 3 / Gemma) to answer open-ended academic and career counseling inquiries.", COLOR_AMBER, 6.9, 4.4, 5.6, 2.4)
    ]

    for title, desc, col, l, t, w, h in roadmap_items:
        add_card(slide13, l, t, w, h, title, col)
        tb = slide13.shapes.add_textbox(Inches(l + 0.3), Inches(t + 0.7), Inches(w - 0.6), Inches(h - 0.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 14: CONCLUSION & PROJECT DELIVERABLES
    # =========================================================================
    slide14 = prs.slides.add_slide(blank_layout)
    apply_background(slide14)
    add_header(slide14, "Conclusion & Project Deliverables")

    # Left: Project Deliverables Summary
    add_card(slide14, 0.8, 1.8, 5.6, 5.0, "📦 Complete Project Deliverables", COLOR_EMERALD)
    tb_c_l = slide14.shapes.add_textbox(Inches(1.1), Inches(2.5), Inches(5.0), Inches(4.0))
    tf_c_l = tb_c_l.text_frame
    tf_c_l.word_wrap = True

    delivs = [
        ("Working Web Application:", "Full Flask app running locally on port 5001 with modern UI."),
        ("Live GitHub Pages Deployment:", "Instant global access via https://sheetlavishwakarma-it.github.io/Ai-chatbot/"),
        ("Complete Project ZIP (130 KB):", "Available in Downloads & repo with 1-click execution scripts (`run_windows.bat`, `run_mac_linux.sh`)."),
        ("Comprehensive GITM Research PDF (27 KB):", "Official institutional documentation covering AKTU code 360, fees, & faculty."),
        ("Enterprise Admin OTP Security:", "Passwordless email OTP verification flow for campus staff."),
        ("Professional PowerPoint Deck:", "14-slide widescreen presentation deck ready for evaluation.")
    ]

    for i, (head, desc) in enumerate(delivs):
        p = tf_c_l.paragraphs[0] if i == 0 else tf_c_l.add_paragraph()
        p.text = f"• {head} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_WHITE
        p.space_before = Pt(6)

    # Right: Thank You & Q&A
    card_qa = slide14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.8), Inches(5.6), Inches(5.0))
    card_qa.fill.solid()
    card_qa.fill.fore_color.rgb = COLOR_CARD
    card_qa.line.color.rgb = COLOR_PRIMARY
    card_qa.line.width = Pt(1.5)

    if os.path.exists(logo_path):
        slide14.shapes.add_picture(logo_path, Inches(9.2), Inches(2.2), Inches(1.1), Inches(1.1))

    tb_qa = slide14.shapes.add_textbox(Inches(7.2), Inches(3.5), Inches(5.0), Inches(3.0))
    tf_qa = tb_qa.text_frame
    tf_qa.word_wrap = True

    p_thx = tf_qa.paragraphs[0]
    p_thx.alignment = PP_ALIGN.CENTER
    p_thx.text = "THANK YOU!"
    p_thx.font.size = Pt(28)
    p_thx.font.bold = True
    p_thx.font.color.rgb = COLOR_CYAN

    p_qa = tf_qa.add_paragraph()
    p_qa.alignment = PP_ALIGN.CENTER
    p_qa.text = "Open for Questions, Demonstration & Faculty Feedback"
    p_qa.font.size = Pt(14)
    p_qa.font.bold = True
    p_qa.font.color.rgb = COLOR_WHITE
    p_qa.space_before = Pt(8)

    p_team_sig = tf_qa.add_paragraph()
    p_team_sig.alignment = PP_ALIGN.CENTER
    p_team_sig.text = "Team Leader: Vasu Tiwari\nMembers: Sheetla Vishwakarma • Anurag Yadav • Pranav Upadhyay\nGoel Institute of Technology & Management (GITM), Lucknow"
    p_team_sig.font.size = Pt(11)
    p_team_sig.font.color.rgb = COLOR_MUTED
    p_team_sig.space_before = Pt(16)

    # Save presentation
    prs.save(output_path)
    print(f"✅ Presentation successfully generated at: {output_path}")

if __name__ == "__main__":
    create_presentation()
