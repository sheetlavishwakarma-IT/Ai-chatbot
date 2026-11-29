"""
scripts/seed_gitm_data.py
==========================
Populates the database with real, comprehensive Goel Institute of Technology
and Management (GITM), Lucknow data (Courses, Fees, Faculty, Qualifications,
Subjects Taught, Infrastructure, Placements, and Contacts).
"""
import os
import sys

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from extensions import db
from models.faq import FAQ
from models.notice import Notice
from models.college_info import CollegeInfo

GITM_FAQS = [
    # ---- 1. About GITM / College Overview ----
    {
        "category": "General",
        "question": "What is Goel Institute of Technology and Management (GITM)?",
        "answer": "Goel Institute of Technology & Management (GITM), Lucknow is a premier engineering and management college under the Goel Group of Institutions (GGI). Established in Lucknow and approved by AICTE New Delhi, it is affiliated with Dr. A.P.J. Abdul Kalam Technical University (AKTU, College Code: 360) and BTEUP for Diploma programs.",
        "keywords": "gitm, about gitm, goel institute, goel college lucknow, aktu code 360, goel group of institutions"
    },
    {
        "category": "Contact",
        "question": "What is the address and location of Goel Institute (GITM) Lucknow?",
        "answer": "Goel Institute is located on Faizabad Road, Near Indira Canal, Anora Kala, Lucknow, Uttar Pradesh – 226028. It is conveniently situated on the Lucknow-Ayodhya National Highway.",
        "keywords": "gitm address, goel college location, where is goel institute, how to reach gitm, faizabad road lucknow"
    },
    {
        "category": "Contact",
        "question": "What are the contact numbers and email for Goel Institute?",
        "answer": "You can reach Goel Institute at helpline numbers: +91-9044068697, +91-9044068698, and +91-9696000444, or email at info@goel.edu.in. Official website: https://goel.edu.in.",
        "keywords": "gitm contact number, goel college phone, email, helpline, enquiry number"
    },
    {
        "category": "General",
        "question": "Who is the Director or Principal of GITM Lucknow?",
        "answer": "Prof. (Dr.) Jainendra Singh Verma is the Principal/Director of Goel Institute of Technology and Management (GITM), Lucknow. The Dean of Academics is Dr. Devendra Agarwal.",
        "keywords": "gitm director, gitm principal, who is principal of gitm, dr jainendra singh verma, dean academics"
    },
    {
        "category": "General",
        "question": "Who is the Chairman and Managing Director of Goel Group?",
        "answer": "Er. Mahesh Kumar Goel is the Chairman and Er. R.P. Goel is the Managing Director of the Goel Group of Institutions.",
        "keywords": "chairman goel group, mahesh kumar goel, managing director, founder goel college"
    },

    # ---- 2. Courses & Specializations ----
    {
        "category": "Courses",
        "question": "What courses are offered at Goel Institute of Technology and Management (GITM)?",
        "answer": "GITM offers B.Tech (CSE, AI & Machine Learning, Data Science, Civil, Mechanical, ECE, Electrical), B.Tech Lateral Entry (Direct 2nd Year), MBA (Dual Specialization), M.Tech (CSE & Engineering), and Diploma / Polytechnic in Engineering. The campus also has Pharmacy (B.Pharm, D.Pharm) under GIPS.",
        "keywords": "gitm courses, btech branches, mba, mtech, polytechnic diploma, programs available, engineering courses"
    },
    {
        "category": "Courses",
        "question": "Does GITM offer Computer Science Engineering with AI, ML or Data Science?",
        "answer": "Yes! GITM offers B.Tech in Computer Science & Engineering (CSE) as well as advanced specialized branches in Artificial Intelligence & Machine Learning (AI & ML) and Data Science, affiliated with AKTU.",
        "keywords": "cse, ai ml, data science, artificial intelligence, computer science branches at gitm"
    },
    {
        "category": "Courses",
        "question": "What specializations are available in MBA at GITM?",
        "answer": "GITM's Department of Management offers a 2-year full-time MBA program with dual specializations in Finance, Marketing, Human Resource Management (HRM), Information Technology (IT), and International Business (IB).",
        "keywords": "mba specializations, finance, marketing, hr, mba branches, mba at gitm"
    },
    {
        "category": "Courses",
        "question": "What Diploma / Polytechnic branches are available at GITM?",
        "answer": "GITM offers 3-year Polytechnic Diplomas in Civil Engineering, Mechanical Engineering (Production/Automobile), and Electrical Engineering, approved by BTEUP and AICTE.",
        "keywords": "diploma branches, polytechnic courses, diploma civil mechanical electrical, bteup diploma"
    },
    {
        "category": "Courses",
        "question": "Can diploma students get direct admission into B.Tech 2nd year (Lateral Entry)?",
        "answer": "Yes, candidates who have passed a 3-year Engineering Diploma or B.Sc. with Mathematics are eligible for B.Tech Lateral Entry directly into the 2nd year (3rd semester) as per AKTU guidelines.",
        "keywords": "lateral entry, btech lateral entry, direct second year, diploma to btech"
    },

    # ---- 3. Fee Structure ----
    {
        "category": "Fees",
        "question": "What is the fee structure for B.Tech at GITM Lucknow?",
        "answer": "The annual tuition fee for B.Tech (all branches including CSE, AI-ML, Data Science, Civil, ME) is ₹78,589 per year, regulated by the Admission and Fee Regulatory Committee (AFRC), UP Government. Total 4-year tuition fee is approximately ₹3,14,356. (University exam fees are charged separately by AKTU).",
        "keywords": "btech fee, btech fee structure, gitm btech fees, how much fee for btech, 78589"
    },
    {
        "category": "Fees",
        "question": "What is the fee for MBA at GITM Lucknow?",
        "answer": "The tuition fee for the MBA program at GITM is ₹78,589 per year (₹1,57,178 total for the 2-year program), as regulated by the AFRC / UP State Government.",
        "keywords": "mba fee, gitm mba fees, mba cost, how much fees for mba"
    },
    {
        "category": "Fees",
        "question": "What is the fee for Diploma / Polytechnic at GITM?",
        "answer": "The tuition fee for Diploma / Polytechnic engineering courses is approximately ₹30,150 per year (~₹90,450 for the 3-year course) as prescribed by the BTEUP/State Government norms.",
        "keywords": "diploma fee, polytechnic fee structure, gitm polytechnic fee, 30150"
    },
    {
        "category": "Fees",
        "question": "What is the fee for B.Pharm and D.Pharm at Goel Institute?",
        "answer": "For Pharmacy under the Goel Group (GIPS): B.Pharm tuition fee is ₹78,589 per year (4 years), and D.Pharm is approximately ₹45,000 per year (2 years).",
        "keywords": "bpharm fee, dpharm fee, pharmacy fee structure, goel pharmacy"
    },
    {
        "category": "Fees",
        "question": "What are the hostel and mess charges at Goel Institute?",
        "answer": "Hostel charges at Goel Institute range between ₹76,000 to ₹1,00,000 per year, depending on the room choice (AC vs. Non-AC, 2-seater or 3-seater sharing). This includes furnished room accommodation, 24/7 security, high-speed Wi-Fi, and 4-time hygienic meals (breakfast, lunch, evening snacks, dinner).",
        "keywords": "hostel fee, mess fee, gitm hostel charges, room rent, ac hostel fee"
    },
    {
        "category": "Fees",
        "question": "Is there a college bus transportation fee?",
        "answer": "Yes, college bus facility is available covering almost all routes across Lucknow (Charbagh, Alambagh, Gomti Nagar, Polytechnic, Munshipulia, Indira Nagar, Hazratganj, etc.). Bus fees range between ₹18,000 to ₹25,000 per year depending on the distance/route.",
        "keywords": "bus fee, transport charges, college bus cost, gitm bus routes"
    },
    {
        "category": "Fees",
        "question": "Can fees be paid in installments at Goel Institute?",
        "answer": "Yes, the college permits semester-wise fee installments. Students can pay online via the student fee portal (UPI, Net Banking, Debit/Credit Cards) or offline at the Accounts Department counter during office hours.",
        "keywords": "fee installment, pay fee in parts, payment methods, accounts counter"
    },

    # ---- 4. Faculty Members, Qualifications & Subjects ----
    {
        "category": "Faculty",
        "question": "Who is the Head of Computer Science & Engineering (CSE) Department?",
        "answer": "Dr. Anita Pal is the Professor and Head of Department (HOD) of Computer Science & Engineering at GITM. She holds a Ph.D. in Computer Science & Engineering from IET Lucknow and specializes in Machine Learning, Advanced Algorithms, and Data Mining.",
        "keywords": "cse hod, dr anita pal, head of computer science, cse department head, anita pal qualification"
    },
    {
        "category": "Faculty",
        "question": "Who is Dr. Devendra Agarwal and what subjects does he teach?",
        "answer": "Dr. Devendra Agarwal is Professor in the Department of Computer Science & Engineering and also serves as the Dean of Academics at GITM. He holds B.Tech, M.Tech, and Ph.D. degrees, with expertise in Operating Systems, Distributed Systems, and Software Engineering.",
        "keywords": "dr devendra agarwal, dean academics, devendra agarwal qualification, operating systems faculty"
    },
    {
        "category": "Faculty",
        "question": "Who are the key professors in Computer Science & Engineering at GITM?",
        "answer": "Key CSE faculty members include: Dr. Anita Pal (HOD & Professor, Ph.D. IET Lucknow - Machine Learning), Dr. Devendra Agarwal (Dean Academics & Professor, Ph.D. - Operating Systems), Dr. Yusuf Perwej (Professor, Ph.D. - Cloud Computing, Cyber Security), Dr. Brijesh Pandey (Assoc. Dean & Assoc. Prof, Ph.D. - Data Structures, Automata), Dr. Deepak Kumar Singh (Professor, Ph.D. - DBMS, Big Data), Dr. Nikhat Akhtar (Professor, Ph.D. - Artificial Intelligence), and Mr. Gopal Chowdhury (Head of Data Science, M.Tech, Ph.D. Pursuing - Python & Deep Learning).",
        "keywords": "cse faculty list, computer science teachers, gitm cse professors, qualifications cse"
    },
    {
        "category": "Faculty",
        "question": "Who is the Head of MBA Department and who are the faculty members?",
        "answer": "Dr. Jyoti Agarwal is the Associate Professor & HOD of the MBA Department (Ph.D. in Management, teaching Marketing & Organizational Behavior). Other prominent MBA faculty include Dr. Taru Gupta (Associate Professor, Ph.D. - Financial Management & Security Analysis), Dr. Surendra Kumar (Associate Professor, Ph.D. - Human Resource Management & Strategic Management), and Mr. Shadab Siddiqui (Assistant Professor, MBA - International Business & Business Analytics).",
        "keywords": "mba hod, dr jyoti agarwal, mba faculty list, taru gupta, surendra kumar, shadab siddiqui, management teachers"
    },
    {
        "category": "Faculty",
        "question": "Who are the faculty members in Civil Engineering at GITM?",
        "answer": "In the Civil Engineering Department: Mr. Raj Kumar Gupta is the HOD & Associate Professor (M.Tech - Structural Analysis & Concrete Technology), Dr. Manish Kumar Agarwal is Professor (Ph.D. - Geotechnical Engg & Surveying), and Dr. Deepika Singh is Associate Professor (Ph.D. - Environmental Engineering). Supported by Assistant Professors including Mr. Omprakash Pal, Ms. Shikha Singh, and Mr. Vijendra Kumar Yadav.",
        "keywords": "civil faculty, civil hod, raj kumar gupta, manish agarwal, deepika singh, civil engineering teachers"
    },
    {
        "category": "Faculty",
        "question": "Who are the faculty members in Mechanical Engineering at GITM?",
        "answer": "In the Mechanical Engineering Department: Mr. Shiv Kumar Tripathi is the Head of Department (M.Tech - Thermodynamics, Heat & Mass Transfer), Dr. Rati Saluja is Professor (Ph.D. - Manufacturing Science & CAD/CAM), and Mr. Ashish Kumar Srivastava is Assistant Professor (M.Tech - Fluid Mechanics & Strength of Materials).",
        "keywords": "mechanical faculty, mechanical hod, shiv kumar tripathi, rati saluja, ashish srivastava, me teachers"
    },
    {
        "category": "Faculty",
        "question": "How can students meet faculty members for clearing doubts?",
        "answer": "Faculty members have designated tutorial and office hours for doubt clearing. Students can also meet professors directly after lectures or book an appointment through their departmental coordinators.",
        "keywords": "doubt clearing, meet faculty, office hours, professor guidance"
    },

    # ---- 5. Campus Facilities & Student Life ----
    {
        "category": "Facilities",
        "question": "How is the canteen at Goel Institute (GITM)?",
        "answer": "Haa, Goel Institute ki canteen bahut achhi hai! Wahan baith ke aaram se dosto ke sath chill kar sakte ho. Garam samosa, sandwiches, chai, coffee, cold drinks aur proper hygienic lunch sab student-friendly pocket rates me milta hai! ☕🥪",
        "keywords": "canteen kaisi hai, gitm canteen, cafeteria, food in campus, canteen khana"
    },
    {
        "category": "Facilities",
        "question": "How are the hostel facilities at Goel Institute?",
        "answer": "Goel Institute me boys aur girls ke liye separate, secure hostels hain. Yahan 24/7 security guards, CCTV surveillance, high-speed Wi-Fi, power backup, study rooms, RO drinking water aur mess facility milti hai. Safe aur friendly environment rehta hai! 🏢✨",
        "keywords": "hostel kaisa hai, hostel facilities, boys hostel, girls hostel, staying at gitm"
    },
    {
        "category": "Facilities",
        "question": "What are the Central Library facilities and timings at GITM?",
        "answer": "GITM has a centrally air-conditioned library open from 9:00 AM to 6:00 PM on working days (with extended hours during exam season). It houses over 40,000+ books, IEEE journals, DELNET e-library access, and quiet reading halls.",
        "keywords": "library timing, library facilities, central library gitm, books borrowing, reading hall"
    },
    {
        "category": "Facilities",
        "question": "What sports and gym facilities are available on campus?",
        "answer": "The campus features extensive sports facilities including full cricket and football grounds, basketball and volleyball courts, badminton courts, table tennis, and an indoor gym equipped with modern fitness equipment.",
        "keywords": "sports facilities, gym, cricket ground, football ground, games at gitm"
    },
    {
        "category": "Facilities",
        "question": "Is Wi-Fi available for students on the GITM campus?",
        "answer": "Yes, high-speed campus-wide Wi-Fi is available across classrooms, academic blocks, the library, and student hostels for all registered students.",
        "keywords": "wifi, campus internet, free wifi gitm, wireless internet"
    },
    {
        "category": "Facilities",
        "question": "Is medical and first-aid facility available on campus?",
        "answer": "Yes, GITM has an on-campus Medical and First-Aid Room with a resident medical attendant, first-aid kits, and ambulance tie-ups with nearby multi-specialty hospitals for emergencies.",
        "keywords": "medical room, first aid, emergency doctor, hospital tie up"
    },

    # ---- 6. Placements & Career Training ----
    {
        "category": "Placements",
        "question": "How are the placements at Goel Institute of Technology and Management?",
        "answer": "Placements at GITM are strong and active! The Training & Placement Cell (CRC) organizes campus recruitment drives with companies like TCS, Infosys, Wipro, Capgemini, HCL, Cognizant, Tech Mahindra, Paytm, and Byju's. Average packages range from ₹3.5 LPA to ₹4.5 LPA, with highest packages reaching ₹10+ LPA! 💼🚀",
        "keywords": "gitm placements, average package, highest package, placement companies, campus placement"
    },
    {
        "category": "Placements",
        "question": "Does GITM provide pre-placement training and mock interviews?",
        "answer": "Yes, the Corporate Resource Centre conducts soft skills workshops, aptitude preparation classes, coding bootcamps, and mock interview rounds starting from the 3rd year to ensure students are industry-ready.",
        "keywords": "placement training, interview preparation, aptitude classes, crc"
    },

    # ---- 7. Admissions & Eligibility ----
    {
        "category": "Admissions",
        "question": "What is the admission procedure for B.Tech at GITM Lucknow?",
        "answer": "Admission to B.Tech is through AKTU UPTAC counselling based on JEE Main scores, or direct admission through the institutional merit quota for eligible candidates with 10+2 (Physics, Maths, and Chemistry/CS with min 45% marks, 40% for SC/ST).",
        "keywords": "btech admission process, how to take admission in gitm, eligibility criteria, jee main aktu counselling"
    },
    {
        "category": "Admissions",
        "question": "What documents are required for admission at GITM?",
        "answer": "Required documents: 10th and 12th Marksheets & Certificates, Transfer Certificate (TC), Migration Certificate, Character Certificate, Category/Caste Certificate (if applicable), Income Certificate, Entrance Exam Scorecard (JEE/CUET), Aadhaar Card copy, and 5 passport-size photographs.",
        "keywords": "documents required, admission documents list, papers needed for admission"
    },
    {
        "category": "Scholarships",
        "question": "Are scholarships available for students at Goel Institute?",
        "answer": "Yes! Eligible students are fully assisted to claim UP Government Post-Matric Scholarships (Samaj Kalyan Vibhag) for Gen/OBC/SC/ST/Minority categories for full or partial tuition fee reimbursement, along with Central National Scholarship Portal (NSP) schemes.",
        "keywords": "scholarship, up scholarship, fee waiver, samaj kalyan, fee reimbursement"
    },

    # ---- 8. Rules & Regulations ----
    {
        "category": "Exams",
        "question": "What is the minimum attendance required at GITM Lucknow?",
        "answer": "As per AKTU and college regulations, maintaining a minimum of 75% attendance in all lectures, tutorials, and practicals is mandatory to be eligible for semester examination hall tickets.",
        "keywords": "attendance rule, 75 percent attendance, minimum attendance, exam eligibility"
    },
    {
        "category": "General",
        "question": "What is the policy regarding ragging at Goel Institute?",
        "answer": "Goel Institute has a strict Zero-Tolerance Anti-Ragging Policy in accordance with Supreme Court and UGC/AICTE regulations. An active Anti-Ragging Committee and Flying Squad ensure complete campus safety for all freshmen.",
        "keywords": "anti ragging, is ragging allowed, ragging rules, safety on campus"
    },
    {
        "category": "General",
        "question": "What are the regular college timings at GITM?",
        "answer": "Regular classes at GITM operate from 9:00 AM to 4:30 PM, Monday through Saturday (with a lunch break from 1:00 PM to 1:45 PM).",
        "keywords": "college timings, class hours, opening time, working hours"
    }
]

GITM_NOTICES = [
    {
        "title": "AKTU Odd Semester Examination Schedule Released",
        "content": "All students are advised to check their semester exam timetable on the official AKTU portal and department notice boards. Ensure your minimum 75% attendance is verified.",
        "active": True
    },
    {
        "title": "Upcoming Campus Recruitment Drive for Final Year B.Tech & MBA",
        "content": "Training & Placement Cell invites eligible students for upcoming pooled campus recruitment drives by TCS, Wipro, and Capgemini. Submit your updated resume at the CRC office.",
        "active": True
    },
    {
        "title": "UP Government Scholarship Form Submission Deadline",
        "content": "Eligible candidates applying for the UP Post-Matric Scholarship are reminded to submit their verified hard copies and required documents at the Scholarship counter.",
        "active": True
    }
]

GITM_COLLEGE_INFO = [
    {
        "category": "About",
        "title": "About Goel Institute of Technology & Management (GITM)",
        "content": "Goel Institute of Technology & Management (GITM), Lucknow is an AICTE-approved, AKTU-affiliated (Code: 360) top technical institution established under the Goel Group of Institutions, offering B.Tech, M.Tech, MBA, and Polytechnic Diploma programs on an eco-friendly campus along Faizabad Road, Lucknow."
    },
    {
        "category": "Contact",
        "title": "Campus Contact & Directions",
        "content": "Campus Address: Faizabad Road, Near Indira Canal, Anora Kala, Lucknow, Uttar Pradesh – 226028. Helpline: +91-9044068697 / 98, +91-9696000444. Website: https://goel.edu.in."
    }
]


def seed_gitm_data():
    app = create_app()
    with app.app_context():
        print("Clearing old demo FAQs and inserting authentic GITM Lucknow data...")
        FAQ.query.delete()
        Notice.query.delete()
        CollegeInfo.query.delete()

        # Insert FAQs
        for faq_data in GITM_FAQS:
            faq = FAQ(
                category=faq_data["category"],
                question=faq_data["question"],
                answer=faq_data["answer"],
                keywords=faq_data.get("keywords", "")
            )
            db.session.add(faq)

        # Insert Notices
        for notice_data in GITM_NOTICES:
            notice = Notice(
                title=notice_data["title"],
                content=notice_data["content"],
                active=notice_data["active"]
            )
            db.session.add(notice)

        # Insert College Info
        for info_data in GITM_COLLEGE_INFO:
            info = CollegeInfo(
                category=info_data["category"],
                title=info_data["title"],
                content=info_data["content"]
            )
            db.session.add(info)

        db.session.commit()
        print(f"[OK] Successfully seeded {len(GITM_FAQS)} authentic GITM FAQs, {len(GITM_NOTICES)} notices, and college info!")


if __name__ == "__main__":
    seed_gitm_data()
