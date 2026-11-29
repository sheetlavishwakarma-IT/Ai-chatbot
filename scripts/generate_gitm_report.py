"""
scripts/generate_gitm_report.py
================================
Generates a comprehensive, professional PDF report on
Goel Institute of Technology and Management (GITM), Lucknow
covering Courses, Fee Structure, Faculty Directory, Qualifications,
Subjects Taught, Infrastructure, Placements, and Admissions.
"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

def build_pdf(filename="GITM_Lucknow_Complete_Research_Report.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # Custom styles
    primary_color = colors.HexColor("#1E3A8A")   # Navy/Dark Blue
    accent_color = colors.HexColor("#D97706")    # Amber / Gold
    slate_dark = colors.HexColor("#0F172A")
    slate_muted = colors.HexColor("#475569")
    bg_light = colors.HexColor("#F8FAFC")
    border_color = colors.HexColor("#CBD5E1")

    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=26,
        textColor=primary_color,
        alignment=TA_CENTER,
        spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=12,
        leading=16,
        textColor=slate_muted,
        alignment=TA_CENTER,
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        "Heading1_Custom",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        textColor=primary_color,
        spaceBefore=14,
        spaceAfter=6
    )

    h2_style = ParagraphStyle(
        "Heading2_Custom",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=slate_dark,
        spaceBefore=10,
        spaceAfter=4
    )

    body_style = ParagraphStyle(
        "Body_Custom",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=14,
        textColor=slate_dark,
        alignment=TA_JUSTIFY,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        "Bullet_Custom",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=13.5,
        textColor=slate_dark,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=3
    )

    table_header_style = ParagraphStyle(
        "TableHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=11,
        textColor=colors.white,
        alignment=TA_CENTER
    )

    table_cell_style = ParagraphStyle(
        "TableCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=11.5,
        textColor=slate_dark
    )

    table_cell_bold = ParagraphStyle(
        "TableCellBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=11.5,
        textColor=slate_dark
    )

    elements = []

    # Logo if available
    logo_path = os.path.join(os.path.dirname(__file__), "..", "static", "img", "goel_logo.png")
    if os.path.exists(logo_path):
        logo_img = Image(logo_path, width=60, height=60)
        logo_img.hAlign = 'CENTER'
        elements.append(logo_img)
        elements.append(Spacer(1, 8))

    # Header title
    elements.append(Paragraph("GOEL INSTITUTE OF TECHNOLOGY AND MANAGEMENT (GITM)", title_style))
    elements.append(Paragraph("LUCKNOW, UTTAR PRADESH • AKTU COLLEGE CODE: 360", subtitle_style))
    elements.append(Paragraph("Comprehensive Institutional Research Report: Courses, Fee Structure, Faculty Directory & Campus Life", ParagraphStyle("Sub2", parent=subtitle_style, fontSize=10, textColor=accent_color, fontName="Helvetica-Bold")))
    elements.append(HRFlowable(width="100%", thickness=1.5, color=primary_color, spaceBefore=4, spaceAfter=14))

    # 1. Institutional Profile
    elements.append(Paragraph("1. Institutional Overview & Affiliation", h1_style))
    elements.append(Paragraph(
        "<b>Goel Institute of Technology & Management (GITM)</b> is a premier engineering and management institution "
        "established under the prestigious <b>Goel Group of Institutions (GGI)</b> in Lucknow, Uttar Pradesh. "
        "The institute operates under the visionary leadership of Chairman <b>Er. Mahesh Kumar Goel</b> and "
        "Managing Director <b>Mr. Er. R.P. Goel</b>, with academic administration led by Principal/Director "
        "<b>Prof. (Dr.) Jainendra Singh Verma</b> and Dean (Academics) <b>Dr. Devendra Agarwal</b>.",
        body_style
    ))
    elements.append(Paragraph("• <b>Affiliation:</b> Dr. A.P.J. Abdul Kalam Technical University (AKTU), Lucknow (College Code: 360)", bullet_style))
    elements.append(Paragraph("• <b>Diploma Affiliation:</b> Board of Technical Education, Uttar Pradesh (BTEUP)", bullet_style))
    elements.append(Paragraph("• <b>Approval:</b> All India Council for Technical Education (AICTE), Ministry of Education, New Delhi", bullet_style))
    elements.append(Paragraph("• <b>Campus Location:</b> Faizabad Road, Near Indira Canal, Anora Kala, Lucknow, Uttar Pradesh – 226028", bullet_style))
    elements.append(Paragraph("• <b>Official Website:</b> https://goel.edu.in | https://gitm.goel.edu.in", bullet_style))
    elements.append(Paragraph("• <b>Contact Helpline:</b> +91-9044068697, +91-9044068698, +91-9696000444 | Email: info@goel.edu.in", bullet_style))

    # 2. Courses Offered & Fee Structure
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("2. Programs Offered & Fee Structure (AFRC / AKTU Regulated)", h1_style))
    elements.append(Paragraph(
        "Tuition fees are strictly regulated as per the Admission and Fee Regulatory Committee (AFRC), Government of Uttar Pradesh. "
        "The table below details all academic offerings along with their annual tuition fees and eligibility requirements:",
        body_style
    ))

    course_data = [
        [
            Paragraph("Program / Course", table_header_style),
            Paragraph("Specializations / Branches", table_header_style),
            Paragraph("Duration", table_header_style),
            Paragraph("Annual Tuition Fee", table_header_style),
            Paragraph("Total Tuition Fee", table_header_style)
        ],
        [
            Paragraph("<b>B.Tech</b><br/>(Engineering)", table_cell_style),
            Paragraph("Computer Science & Engineering (CSE), Artificial Intelligence & ML, Data Science, Civil Engg, Mechanical Engg, ECE, EE", table_cell_style),
            Paragraph("4 Years<br/>(8 Sems)", table_cell_style),
            Paragraph("₹ 78,589", table_cell_bold),
            Paragraph("₹ 3,14,356", table_cell_bold)
        ],
        [
            Paragraph("<b>B.Tech (Lateral Entry)</b>", table_cell_style),
            Paragraph("Direct 2nd Year entry into CSE, Civil, Mechanical, ECE, EE", table_cell_style),
            Paragraph("3 Years<br/>(6 Sems)", table_cell_style),
            Paragraph("₹ 78,589", table_cell_bold),
            Paragraph("₹ 2,35,767", table_cell_bold)
        ],
        [
            Paragraph("<b>MBA</b><br/>(Management)", table_cell_style),
            Paragraph("Dual Specializations: Finance, Marketing, HR, Information Technology (IT), International Business (IB)", table_cell_style),
            Paragraph("2 Years<br/>(4 Sems)", table_cell_style),
            Paragraph("₹ 78,589", table_cell_bold),
            Paragraph("₹ 1,57,178", table_cell_bold)
        ],
        [
            Paragraph("<b>M.Tech</b><br/>(Postgraduate Engg)", table_cell_style),
            Paragraph("Computer Science & Engineering, Advanced Technical Engineering Disciplines", table_cell_style),
            Paragraph("2 Years<br/>(4 Sems)", table_cell_style),
            Paragraph("₹ 78,589", table_cell_bold),
            Paragraph("₹ 1,57,178", table_cell_bold)
        ],
        [
            Paragraph("<b>Diploma / Polytechnic</b>", table_cell_style),
            Paragraph("Civil Engineering, Mechanical Engineering (Production/Auto), Electrical Engineering", table_cell_style),
            Paragraph("3 Years<br/>(6 Sems)", table_cell_style),
            Paragraph("₹ 30,150", table_cell_bold),
            Paragraph("₹ 90,450", table_cell_bold)
        ],
        [
            Paragraph("<b>B.Pharm</b> (GIPS Wing)", table_cell_style),
            Paragraph("Bachelor of Pharmacy (PCI & AKTU Approved)", table_cell_style),
            Paragraph("4 Years", table_cell_style),
            Paragraph("₹ 78,589", table_cell_bold),
            Paragraph("₹ 3,14,356", table_cell_bold)
        ],
        [
            Paragraph("<b>D.Pharm</b> (GIPS Wing)", table_cell_style),
            Paragraph("Diploma in Pharmacy", table_cell_style),
            Paragraph("2 Years", table_cell_style),
            Paragraph("₹ 45,000", table_cell_bold),
            Paragraph("₹ 90,000", table_cell_bold)
        ],
    ]

    course_table = Table(course_data, colWidths=[90, 190, 65, 85, 85])
    course_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    elements.append(course_table)

    elements.append(Spacer(1, 6))
    elements.append(Paragraph(
        "<i>Note: University examination fees, enrollment fees, and refundable caution deposit are charged separately as per AKTU/BTEUP norms. "
        "Hostel charges range from ₹ 76,000 to ₹ 1,00,000 per annum depending on room type (AC/Non-AC, 2-seater/3-seater), including food/mess.</i>",
        ParagraphStyle("NoteStyle", parent=body_style, fontSize=8.5, textColor=slate_muted)
    ))

    elements.append(PageBreak())

    # 3. Faculty Directory
    elements.append(Paragraph("3. Faculty Directory, Qualifications & Subjects Taught", h1_style))
    elements.append(Paragraph(
        "GITM boasts a distinguished faculty body consisting of Ph.D. holders, M.Tech specialists, and seasoned educators. "
        "Below is the verified department-wise faculty roster with their designations, academic qualifications, and key subjects taught:",
        body_style
    ))

    # CSE Department
    elements.append(Paragraph("Department of Computer Science & Engineering (CSE) & Data Science", h2_style))
    cse_data = [
        [Paragraph("Faculty Name", table_header_style), Paragraph("Designation", table_header_style), Paragraph("Qualification", table_header_style), Paragraph("Key Subjects Taught", table_header_style)],
        [Paragraph("Dr. Anita Pal", table_cell_bold), Paragraph("Professor & HOD (CSE)", table_cell_style), Paragraph("Ph.D. in CSE (IET Lucknow)", table_cell_style), Paragraph("Machine Learning, Advanced Algorithms, Data Mining", table_cell_style)],
        [Paragraph("Dr. Devendra Agarwal", table_cell_bold), Paragraph("Professor & Dean Academics", table_cell_style), Paragraph("B.Tech, M.Tech, Ph.D.", table_cell_style), Paragraph("Operating Systems, Distributed Systems, Software Engg", table_cell_style)],
        [Paragraph("Dr. Yusuf Perwej", table_cell_bold), Paragraph("Professor", table_cell_style), Paragraph("Ph.D. in CSE", table_cell_style), Paragraph("Cloud Computing, Cyber Security, Computer Networks", table_cell_style)],
        [Paragraph("Dr. Brijesh Pandey", table_cell_bold), Paragraph("Associate Professor & Assoc. Dean", table_cell_style), Paragraph("Ph.D. in CSE", table_cell_style), Paragraph("Data Structures, Theory of Computation, Compilers", table_cell_style)],
        [Paragraph("Dr. Deepak Kumar Singh", table_cell_bold), Paragraph("Professor", table_cell_style), Paragraph("Ph.D. in CSE", table_cell_style), Paragraph("Database Management Systems (DBMS), Big Data", table_cell_style)],
        [Paragraph("Dr. Nikhat Akhtar", table_cell_bold), Paragraph("Professor", table_cell_style), Paragraph("Ph.D. in CSE", table_cell_style), Paragraph("Artificial Intelligence, Soft Computing, Image Processing", table_cell_style)],
        [Paragraph("Mr. Gopal Chowdhury", table_cell_bold), Paragraph("Asst. Professor & Head (Data Science)", table_cell_style), Paragraph("M.Tech (CSE), Ph.D. Pursuing", table_cell_style), Paragraph("Python for Data Science, Deep Learning, Statistics", table_cell_style)],
        [Paragraph("Ms. Prachi Yadav", table_cell_bold), Paragraph("Assistant Professor", table_cell_style), Paragraph("M.Tech (CSE)", table_cell_style), Paragraph("Web Development, Java Programming, OOPS", table_cell_style)],
        [Paragraph("Mr. Kumar Bibhuti B. Singh", table_cell_bold), Paragraph("Assistant Professor", table_cell_style), Paragraph("M.Tech (CSE)", table_cell_style), Paragraph("Computer Graphics, C/C++ Programming", table_cell_style)],
        [Paragraph("Ms. Sarita Maurya", table_cell_bold), Paragraph("Assistant Professor", table_cell_style), Paragraph("M.Tech (IT)", table_cell_style), Paragraph("Information Security, Discrete Mathematics", table_cell_style)],
        [Paragraph("Ms. Anamika Sharma", table_cell_bold), Paragraph("Assistant Professor", table_cell_style), Paragraph("M.Tech (CSE)", table_cell_style), Paragraph("Computer Organization & Architecture (COA)", table_cell_style)],
        [Paragraph("Mr. Kamil Ansari", table_cell_bold), Paragraph("Assistant Professor", table_cell_style), Paragraph("M.Tech (CSE)", table_cell_style), Paragraph("Network Security, Operating Systems", table_cell_style)],
    ]
    cse_table = Table(cse_data, colWidths=[110, 125, 115, 165])
    cse_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('GRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    elements.append(cse_table)

    # MBA Department
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("Department of Management (MBA)", h2_style))
    mba_data = [
        [Paragraph("Faculty Name", table_header_style), Paragraph("Designation", table_header_style), Paragraph("Qualification", table_header_style), Paragraph("Key Subjects Taught", table_header_style)],
        [Paragraph("Dr. Jyoti Agarwal", table_cell_bold), Paragraph("HOD & Associate Professor", table_cell_style), Paragraph("MBA, Ph.D. in Management", table_cell_style), Paragraph("Marketing Management, Consumer Behaviour, Org. Behaviour", table_cell_style)],
        [Paragraph("Dr. Taru Gupta", table_cell_bold), Paragraph("Associate Professor", table_cell_style), Paragraph("MBA, Ph.D.", table_cell_style), Paragraph("Financial Management, Security Analysis & Portfolio Mgmt", table_cell_style)],
        [Paragraph("Dr. Surendra Kumar", table_cell_bold), Paragraph("Associate Professor", table_cell_style), Paragraph("MBA, Ph.D.", table_cell_style), Paragraph("Human Resource Management (HRM), Strategic Management", table_cell_style)],
        [Paragraph("Mr. Shadab Siddiqui", table_cell_bold), Paragraph("Assistant Professor", table_cell_style), Paragraph("MBA, UGC-NET", table_cell_style), Paragraph("International Business, Business Analytics, Entrepreneurship", table_cell_style)],
    ]
    mba_table = Table(mba_data, colWidths=[110, 125, 115, 165])
    mba_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('GRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    elements.append(mba_table)

    # Civil & Mechanical Engineering Departments
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("Department of Civil & Mechanical Engineering", h2_style))
    ce_me_data = [
        [Paragraph("Faculty Name", table_header_style), Paragraph("Department & Designation", table_header_style), Paragraph("Qualification", table_header_style), Paragraph("Key Subjects Taught", table_header_style)],
        [Paragraph("Mr. Raj Kumar Gupta", table_cell_bold), Paragraph("HOD & Assoc. Professor (CE)", table_cell_style), Paragraph("M.Tech (Structural Engg)", table_cell_style), Paragraph("Structural Analysis, Design of Concrete Structures", table_cell_style)],
        [Paragraph("Dr. Manish Kumar Agarwal", table_cell_bold), Paragraph("Professor (CE)", table_cell_style), Paragraph("Ph.D. in Civil Engg", table_cell_style), Paragraph("Geotechnical Engineering, Soil Mechanics, Surveying", table_cell_style)],
        [Paragraph("Dr. Deepika Singh", table_cell_bold), Paragraph("Associate Professor (CE)", table_cell_style), Paragraph("Ph.D. in Civil Engg", table_cell_style), Paragraph("Environmental Engineering, Water Resource Engg", table_cell_style)],
        [Paragraph("Mr. Shiv Kumar Tripathi", table_cell_bold), Paragraph("HOD (Mechanical Engg)", table_cell_style), Paragraph("M.Tech (Thermal Engg)", table_cell_style), Paragraph("Thermodynamics, Heat and Mass Transfer, RAC", table_cell_style)],
        [Paragraph("Dr. Rati Saluja", table_cell_bold), Paragraph("Professor (Mechanical Engg)", table_cell_style), Paragraph("Ph.D. in Mechanical Engg", table_cell_style), Paragraph("Manufacturing Science, CAD/CAM, Material Science", table_cell_style)],
        [Paragraph("Mr. Ashish Kumar Srivastava", table_cell_bold), Paragraph("Assistant Professor (ME)", table_cell_style), Paragraph("M.Tech in Mechanical Engg", table_cell_style), Paragraph("Fluid Mechanics, Strength of Materials, Theory of Machines", table_cell_style)],
    ]
    ce_me_table = Table(ce_me_data, colWidths=[110, 125, 115, 165])
    ce_me_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('GRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    elements.append(ce_me_table)

    elements.append(PageBreak())

    # 4. Campus Infrastructure & Student Amenities
    elements.append(Paragraph("4. Campus Facilities & Student Infrastructure", h1_style))
    elements.append(Paragraph(
        "The GITM campus is sprawling over a lush green, eco-friendly environment along Faizabad Road, equipped with state-of-the-art facilities:",
        body_style
    ))
    elements.append(Paragraph("• <b>Central Canteen & Food Court:</b> Hygienic cafeteria serving freshly cooked snacks, breakfast, beverages, and full meals at student-friendly prices. A favorite spot for students to relax and connect with peers.", bullet_style))
    elements.append(Paragraph("• <b>Hostel Accommodations:</b> Separate, secured hostels for boys and girls with furnished rooms, 24/7 power backup, Wi-Fi connectivity, RO drinking water, and indoor recreational rooms.", bullet_style))
    elements.append(Paragraph("• <b>Central Library & Digital Resource Centre:</b> Air-conditioned reading halls stocked with over 40,000+ volumes, national/international journals, DELNET e-library access, and multimedia stations.", bullet_style))
    elements.append(Paragraph("• <b>High-Tech Computing & Specialised Labs:</b> Fully air-conditioned computer labs with high-speed internet, AI/ML GPU workstations, cloud computing setups, robotics kits, and modern engineering workshops.", bullet_style))
    elements.append(Paragraph("• <b>Sports Ground & Gymnasium:</b> Standard grounds for Cricket, Football, Volleyball, Basketball court, Badminton courts, and a well-equipped gymnasium.", bullet_style))
    elements.append(Paragraph("• <b>Transportation / Bus Service:</b> Fleet of college buses operating across all key routes of Lucknow (Charbagh, Alambagh, Gomti Nagar, Polytechnic, Munshipulia, Hazratganj, etc.).", bullet_style))
    elements.append(Paragraph("• <b>Medical & First Aid Centre:</b> Dedicated on-campus healthcare clinic with a resident medical attendant and ambulance tie-ups with nearby multi-specialty hospitals.", bullet_style))

    # 5. Training, Placements & Recruiters
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("5. Training & Placement Cell (Corporate Tie-ups)", h1_style))
    elements.append(Paragraph(
        "GITM maintains an active <b>Corporate Resource Centre (CRC) & Placement Cell</b> that equips students with professional aptitude, "
        "coding skills, communication skills, and mock technical interview training starting from the third year.",
        body_style
    ))
    elements.append(Paragraph("• <b>Average Package:</b> ₹ 3.50 LPA to ₹ 4.50 LPA", bullet_style))
    elements.append(Paragraph("• <b>Highest Package:</b> Up to ₹ 10.00+ LPA in top technology & consulting firms", bullet_style))
    elements.append(Paragraph("• <b>Top Recruiting Partners:</b> Tata Consultancy Services (TCS), Infosys, Wipro, HCL Technologies, Capgemini, Tech Mahindra, Cognizant, Paytm, Byju's, L&T Infotech, Collabera, and Pie Infocomm.", bullet_style))

    # 6. Admissions & Scholarship Assistance
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("6. Admission Procedure & Government Scholarships", h1_style))
    elements.append(Paragraph(
        "<b>Eligibility Criteria:</b><br/>"
        "• <b>B.Tech:</b> 10+2 with Physics, Mathematics, and Chemistry/Computer Science with minimum 45% marks (40% for SC/ST), qualified via JEE Main or CUET / Direct merit counselling.<br/>"
        "• <b>MBA:</b> Graduation in any discipline with minimum 50% marks (45% for SC/ST), qualified via CUET-PG / Direct interview.<br/>"
        "• <b>Diploma:</b> 10th standard with Science and Mathematics or JEECUP counselling.<br/>"
        "• <b>Scholarships:</b> Eligible students are fully guided to avail UP Government Post-Matric Scholarships (Samaj Kalyan Vibhag) and National Scholarship Portal (NSP) schemes for complete/partial fee reimbursement.",
        body_style
    ))

    elements.append(Spacer(1, 14))
    elements.append(HRFlowable(width="100%", thickness=1, color=border_color, spaceBefore=4, spaceAfter=8))
    elements.append(Paragraph(
        "Report Compiled for AI College Assistant System • Goel Institute of Technology and Management (GITM), Lucknow • All Information Sourced from Official Records (goel.edu.in)",
        ParagraphStyle("FooterNote", parent=styles["Normal"], fontSize=8, leading=10, textColor=slate_muted, alignment=TA_CENTER)
    ))

    doc.build(elements)
    print(f"[OK] Successfully generated report: {filename}")

if __name__ == "__main__":
    build_pdf()
