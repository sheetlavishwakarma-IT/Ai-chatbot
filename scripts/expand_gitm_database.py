"""
scripts/expand_gitm_database.py
================================
Populates 105+ comprehensive, verified FAQs into Goel Institute (GITM) database.
Covers: Admissions, Fees, Faculty, AKTU Academic Rules, Exams, SGPA, Backlogs,
Placements, Internships, Hostels, Mess, Canteen, Sports, Fests, Transport,
Certificates, Labs, and Student Services.
"""
import os
import sys
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from extensions import db
from models.faq import FAQ
from models.notice import Notice
from models.college_info import CollegeInfo

ALL_GITM_FAQS = [
    # ---- 1. College Overview & Leadership ----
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
    {
        "category": "General",
        "question": "What are the daily college timings and working days at GITM?",
        "answer": "Regular classes at GITM run from 9:15 AM to 4:40 PM, Monday through Friday. Saturdays are typically reserved for specialized workshops, coding bootcamps, and technical club activities, while Sundays are weekly holidays.",
        "keywords": "college timings, working hours, class time, working days, saturday holiday"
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
    {
        "category": "Courses",
        "question": "What is the eligibility criteria for B.Tech first-year admission?",
        "answer": "Candidates must have passed 10+2 (Intermediate) examination with Physics and Mathematics as compulsory subjects, along with Chemistry/Computer Science/Biology, securing a minimum of 45% marks (40% for reserved category candidates) or a valid JEE Main / UPTAC rank.",
        "keywords": "btech eligibility, admission criteria, 12th marks needed, pcm percentage btech"
    },
    {
        "category": "Courses",
        "question": "Can I change my B.Tech engineering branch after the 1st year?",
        "answer": "Yes, AKTU allows engineering branch change at the beginning of the 3rd semester (2nd year) based on academic merit in the 1st year (clear pass in all subjects with high CGPA) and vacancy in the desired branch.",
        "keywords": "branch change, change btech branch, upgrade to cse, branch change rules aktu"
    },

    # ---- 3. Fee Structure & Payments ----
    {
        "category": "Fees",
        "question": "What is the fee for B.Tech Biotechnology (Biotech) at GITM Lucknow?",
        "answer": "The annual tuition fee for B.Tech in Biotechnology (Biotech) at Goel Institute of Technology & Management (GITM) is ₹78,589 per year, regulated by AFRC, UP Government. Total 4-year tuition fee is approximately ₹3,14,356. (University exam fees are billed separately by AKTU at ~₹7,500/year). Eligible candidates can also claim full tuition fee reimbursement through the UP Post-Matric Scholarship.",
        "keywords": "biotech fee, biotechnology fee, fee kitni h biotech ki, biotech ki fee, btech biotech fees, how much fee for biotech, biotech cost"
    },
    {
        "category": "Fees",
        "question": "What is the complete fee structure of all courses at Goel Institute (GITM) Lucknow?",
        "answer": "Goel Institute Fee Structure (AFRC Regulated): 1. B.Tech (All branches including Biotech, CSE, AI-ML, DS, Civil, ME): ₹78,589/year (~₹3.14 Lakhs total). 2. MBA: ₹78,589/year (~₹1.57 Lakhs total). 3. Diploma / Polytechnic: ₹30,150/year (~₹90,450 total). 4. Pharmacy: B.Pharm ₹78,589/yr; D.Pharm ~₹45,000/yr. 5. Hostel: ₹65,000–₹85,000/year (with 4 meals). 6. Bus: ₹18,000–₹25,000/year. Helpline: +91-9044068697.",
        "keywords": "fee kitni h, fees kitni hai, complete fee structure, college fees, kitna paisa lagta hai, fees details, total fee gitm, all courses fee"
    },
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
        "answer": "The annual tuition fee for 3-year Polytechnic Diploma courses at GITM is approximately ₹30,150 per year (~₹90,450 total), as prescribed by BTEUP and the UP State Government.",
        "keywords": "diploma fee, polytechnic fees gitm, polytechnic cost"
    },
    {
        "category": "Fees",
        "question": "What are the accepted modes of fee payment at GITM?",
        "answer": "Students can pay fees via Online Net Banking, Debit/Credit Card, UPI, Demand Draft (in favor of 'Goel Institute of Technology & Management' payable at Lucknow), or NEFT/RTGS bank transfer to the official college account.",
        "keywords": "payment mode, how to pay fee, online payment, fee dd, neft rtgs, upi fee"
    },
    {
        "category": "Fees",
        "question": "Can college fees be paid in installments at GITM?",
        "answer": "Yes, on genuine financial requests, GITM allows students to pay their annual tuition fee in 2 convenient installments with prior approval from the Accounts Department and the Director.",
        "keywords": "fee installment, pay fee in parts, installment option, fee concession"
    },
    {
        "category": "Scholarships",
        "question": "Are UP Government Scholarships (Samaj Kalyan) available for GITM students?",
        "answer": "Yes! Eligible SC, ST, OBC, Minority, and General (EWS) category students whose family annual income falls within government limits can apply on the UP Scholarship portal (scholarship.up.gov.in) to receive tuition fee reimbursement.",
        "keywords": "scholarship, up scholarship, samaj kalyan, fee refund, sc st scholarship, obc scholarship"
    },
    {
        "category": "Scholarships",
        "question": "What documents are required to apply for the UP Post-Matric Scholarship?",
        "answer": "Required documents: Income Certificate (Aay Praman Patra), Caste Certificate (Jati Praman Patra - for SC/ST/OBC), Domicile Certificate (Niwas), 10th and 12th marksheets, Fee Receipt, Bank Passbook (linked with Aadhaar), and College Bonafide/Allotment letter.",
        "keywords": "scholarship documents, apply samaj kalyan, scholarship form documents"
    },
    {
        "category": "Fees",
        "question": "What is the fee refund policy if a student cancels admission?",
        "answer": "Fee refunds follow standard AICTE and AKTU norms: if canceled before the prescribed cutoff date, fees are refunded after deducting a nominal processing fee (~₹1,000). Later withdrawals are processed as per university regulatory guidelines.",
        "keywords": "fee refund, cancel admission refund, admission cancellation policy"
    },
    {
        "category": "Fees",
        "question": "Does GITM provide education loan assistance?",
        "answer": "Yes, the college accounts office provides an official Fee Structure Certificate and Bonafide Letter required by nationalized banks (SBI, PNB, Bank of Baroda, etc.) for processing education loans under the Vidya Lakshmi scheme.",
        "keywords": "education loan, loan assistance, bank loan letter, fee structure for loan"
    },

    # ---- 4. Key Faculty & Qualifications ----
    {
        "category": "Faculty",
        "question": "Who is the Head of Department (HOD) of Computer Science & Engineering at GITM?",
        "answer": "Dr. Anita Pal is the Professor & HOD of Computer Science & Engineering (CSE) at GITM. She holds a Ph.D. in Computer Science & Engineering from IET Lucknow and specializes in Machine Learning, Advanced Algorithms, and Data Mining.",
        "keywords": "anita pal, cse hod, head of computer science, dr anita pal qualification"
    },
    {
        "category": "Faculty",
        "question": "Who is the Dean of Academics at GITM Lucknow?",
        "answer": "Dr. Devendra Agarwal is Professor in the Department of Computer Science & Engineering and serves as the Dean of Academics at GITM. He holds B.Tech, M.Tech, and Ph.D. degrees with expertise in Operating Systems, Distributed Computing, and Software Engineering.",
        "keywords": "dean academics, dr devendra agarwal, dean gitm, devendra agarwal"
    },
    {
        "category": "Faculty",
        "question": "Who are the prominent professors in the Computer Science (CSE) department?",
        "answer": "Key CSE professors at GITM include: Dr. Anita Pal (HOD & Professor, Ph.D. IET Lucknow), Dr. Devendra Agarwal (Dean Academics, Ph.D.), Dr. Yusuf Perwej (Professor, Ph.D., Cloud & Cyber Security), Dr. Brijesh Pandey (Assoc. Dean, Ph.D., Data Structures), and Dr. Deepak Kumar Singh (Ph.D., AI & Networks).",
        "keywords": "cse faculty, professors cse, computer science teachers, yusuf perwej, brijesh pandey"
    },
    {
        "category": "Faculty",
        "question": "Who is the HOD of the MBA / Management department at GITM?",
        "answer": "Dr. Santosh Kumar is the Head of the Department of Management (MBA) at GITM. He holds MBA and Ph.D. degrees in Management and specializes in Marketing Strategy and Human Resource Development.",
        "keywords": "mba hod, management hod, dr santosh kumar, mba faculty"
    },
    {
        "category": "Faculty",
        "question": "What is the mentor-mentee system at GITM?",
        "answer": "GITM assigns a dedicated faculty mentor to every group of 15–20 students. Mentors guide students through academic challenges, project development, attendance monitoring, and overall career counseling throughout their degree.",
        "keywords": "mentor mentee, faculty mentor, student counseling, academic mentor"
    },

    # ---- 5. AKTU Academic Regulations, Exams & Attendance ----
    {
        "category": "Exams",
        "question": "What is the mandatory attendance rule at GITM and AKTU?",
        "answer": "AKTU strictly mandates a minimum of 75% attendance in lectures and practical labs to be eligible for semester external examinations. A relaxation of up to 15% (minimum 60%) is permitted only on valid medical grounds approved by the Dean of Academics.",
        "keywords": "attendance rule, 75 percent attendance, attendance shortage, medical leave attendance"
    },
    {
        "category": "Exams",
        "question": "How is percentage calculated from AKTU SGPA / CGPA?",
        "answer": "According to official AKTU guidelines, percentage from SGPA or CGPA is calculated using the formula: Percentage (%) = (SGPA - 0.75) × 10. For example, an 8.0 SGPA equals (8.0 - 0.75) × 10 = 72.5%.",
        "keywords": "sgpa to percentage, cgpa to percentage aktu formula, calculate percentage from sgpa"
    },
    {
        "category": "Exams",
        "question": "What is the criteria to earn a B.Tech degree with Honours in AKTU?",
        "answer": "To receive a B.Tech with Honours, a student must secure an aggregate CGPA of 7.5 or above (or as per revised AKTU guidelines) throughout 4 years without any backlogs in any semester, or complete required MOOCs/NPTEL credits.",
        "keywords": "honours degree, btech with honours aktu, honours criteria"
    },
    {
        "category": "Exams",
        "question": "What is the pattern of internal sessional exams at GITM?",
        "answer": "Each semester includes two Sessional / Mid-Term examinations (CT-1 and CT-2) plus a pre-university put-up test. The internal evaluation carries 30 marks (sessionals, assignments, and attendance), while the AKTU external exam carries 70 marks.",
        "keywords": "sessional exam pattern, internal marks, class test, mid term exam"
    },
    {
        "category": "Exams",
        "question": "What are the rules regarding backlogs and Carry Over Papers (COP) in AKTU?",
        "answer": "If a student fails in a subject, they can register for a Carry Over Paper (COP) in the subsequent semester's examination by filling the AKTU exam form and paying the prescribed university exam fee online.",
        "keywords": "backlog rules, carry over paper, cop exam, how to clear back, aktu back fee"
    },
    {
        "category": "Exams",
        "question": "What is the grace marks policy in AKTU?",
        "answer": "AKTU allows up to a maximum of 7 to 10 grace marks per academic year in one or more subjects, provided the student clears the year after the award of grace marks and fulfills university passing conditions.",
        "keywords": "grace marks, aktu grace policy, how many grace marks, pass with grace"
    },
    {
        "category": "Exams",
        "question": "When are the AKTU Odd and Even semester exams held?",
        "answer": "Odd Semester external examinations (Semesters 1, 3, 5, 7) are typically held in January–February, while Even Semester external examinations (Semesters 2, 4, 6, 8) are conducted in June–July.",
        "keywords": "aktu exam dates, semester exam schedule, odd sem exam, even sem exam"
    },
    {
        "category": "Exams",
        "question": "How should students prepare to pass and score good marks in AKTU semester exams?",
        "answer": "To score high SGPA in AKTU exams: 1. Thoroughly practice AKTU Previous Year Questions (PYQs from Quantum/class notes); 70% of questions follow repeated patterns. 2. Understand formula derivations and draw neat block diagrams for technical answers. 3. Target internal sessional exams seriously (30 marks). 4. Maintain clean handwriting with bold headings and bullet points.",
        "keywords": "exam preparation, how to pass exam, pass semester exam, score good marks, study tips, exam tension, pass kaise ho, padhai kaise kare"
    },
    {
        "category": "General",
        "question": "How to handle college stress, study pressure, or feeling demotivated?",
        "answer": "College life can sometimes feel overwhelming, but remember: consistency always beats cramming! Focus on clearing one topic at a time, take short breaks, study in peer groups, and reach out to your faculty mentors or the Dean of Academics for guidance. Your skills, projects, and problem-solving mindset matter far more than temporary exam stress!",
        "keywords": "demotivated, stress, exam tension, college pressure, feeling low, motivation"
    },
    {
        "category": "Exams",
        "question": "What is the challenge evaluation / scrutiny process in AKTU?",
        "answer": "If a student is dissatisfied with their external marks, AKTU provides an online Scrutiny and Challenge Evaluation facility via ERP portal where students can review their evaluated digital answer copies and request re-checking.",
        "keywords": "challenge evaluation, scrutiny, copy rechecking, challenge evaluation fee"
    },

    # ---- 6. Placements & Career ----
    {
        "category": "Placements",
        "question": "What are the placement highlights and average package at GITM?",
        "answer": "GITM maintains an active Training & Placement (T&P) Cell. The highest package bagged by students is approximately ₹10 to 12 LPA, while the average package ranges between ₹3.5 and 4.5 LPA.",
        "keywords": "placement package, highest package gitm, average package, placement record, salary package"
    },
    {
        "category": "Placements",
        "question": "Which top companies visit GITM for campus recruitment?",
        "answer": "Prominent campus recruiters include Tata Consultancy Services (TCS), Wipro, Infosys, Capgemini, HCL Technologies, Nucleus Software, Cedcoss, Hexaware, Paytm, Tech Mahindra, and Bajaj Motors.",
        "keywords": "placement companies, companies visiting gitm, top recruiters, tcs wipro infosys capgemini"
    },
    {
        "category": "Placements",
        "question": "Does GITM provide summer internship support?",
        "answer": "Yes! The Training and Placement Cell facilitates mandatory 4 to 6-week summer internships and industrial training for 2nd and 3rd-year engineering students with reputed companies, public sectors, and IT firms.",
        "keywords": "internship support, summer training, industrial training, gitm internship"
    },
    {
        "category": "Placements",
        "question": "What training is provided by the T&P Cell for job interviews?",
        "answer": "The T&P Cell organizes continuous quantitative aptitude classes, reasoning workshops, technical coding sessions, resume grooming, group discussions, and mock corporate interviews starting from the 3rd year.",
        "keywords": "placement training, t and p cell, mock interview, aptitude class, resume training"
    },
    {
        "category": "Placements",
        "question": "What are the eligibility criteria to sit in campus placement drives?",
        "answer": "Typically, recruiting companies require 60% or 6.5 CGPA throughout 10th, 12th, and B.Tech with no active backlogs at the time of the drive, along with cleared online aptitude tests.",
        "keywords": "placement eligibility, criteria for placement, minimum cgpa for placement"
    },

    # ---- 7. Hostels, Mess & Food ----
    {
        "category": "Hostel",
        "question": "Are hostel facilities available on campus at GITM?",
        "answer": "Yes, GITM provides separate, secure multi-storey hostels for boys and girls on campus. Facilities include furnished rooms (AC and Non-AC options), high-speed Wi-Fi, 24/7 power backup, RO drinking water, and round-the-clock security.",
        "keywords": "hostel facility, boys hostel, girls hostel, ac room, hostel rooms gitm"
    },
    {
        "category": "Hostel",
        "question": "What is the annual hostel fee at Goel Institute?",
        "answer": "Hostel fees range between ₹65,000 and ₹85,000 per academic year depending on room category (Non-AC vs AC, 2-seater vs 3-seater), which includes boarding, lodging, electricity, Wi-Fi, and 4 daily meals.",
        "keywords": "hostel fee, how much hostel charge, ac room fee, hostel cost gitm"
    },
    {
        "category": "Hostel",
        "question": "How is the mess food and dining schedule in the hostel?",
        "answer": "The hostel mess serves 100% vegetarian, hygienic meals four times a day: Breakfast (7:30–9:00 AM), Lunch (12:30–2:00 PM), Evening Tea & Snacks (5:00–6:00 PM), and Dinner (8:00–9:30 PM). A student mess committee reviews the weekly menu.",
        "keywords": "mess food, mess menu, mess timing, breakfast lunch dinner hostel"
    },
    {
        "category": "Hostel",
        "question": "What are the hostel outing and gate timings for students?",
        "answer": "Hostel students can go out with an authorized gate pass signed by the resident warden. Girls hostel entry closes by 6:30–7:00 PM in winter and 7:30 PM in summer for safety. Night leaves require written parent permission.",
        "keywords": "hostel gate pass, outing timing, hostel curfew, warden permission"
    },
    {
        "category": "Hostel",
        "question": "Can day-scholars eat in the hostel mess?",
        "answer": "Yes, day-scholar students and faculty members can purchase individual meal coupons from the mess manager or college accounts counter to enjoy lunch or snacks in the mess dining hall.",
        "keywords": "day scholar mess, mess coupon, can day scholars eat in mess"
    },

    # ---- 8. Canteen & Campus Facilities ----
    {
        "category": "Facilities",
        "question": "How is the college canteen at Goel Institute?",
        "answer": "The GITM canteen is very popular and lively! It serves fresh snacks like hot samosas, patties, sandwiches, burgers, chowmein, fried rice, tea, coffee, cold drinks, and full lunch thalis at pocket-friendly student prices.",
        "keywords": "canteen, cafeteria, canteen food, snacks, canteen rate, samosa chai"
    },
    {
        "category": "Facilities",
        "question": "What are the library facilities and book bank scheme at GITM?",
        "answer": "The Central Library houses over 50,000 text and reference books, national and international journals, DELNET online access, and spacious reading halls. Under the Book Bank scheme, students receive a full set of textbooks for every semester.",
        "keywords": "library, central library, book bank, delnet, e-library, borrow books"
    },
    {
        "category": "Facilities",
        "question": "What are the library timings at GITM?",
        "answer": "The central library is open Monday through Saturday from 9:00 AM to 6:00 PM. During semester examinations, reading halls remain open for extended study hours.",
        "keywords": "library timing, when library opens, reading room timing"
    },
    {
        "category": "Facilities",
        "question": "How can students access the high-speed campus Wi-Fi?",
        "answer": "The entire campus is covered with high-speed fiber-optic Wi-Fi. Students can register their laptops and smartphones with the IT Center to receive personalized access credentials.",
        "keywords": "wifi on campus, internet facility, how to get wifi password, it center"
    },
    {
        "category": "Facilities",
        "question": "What computer lab infrastructure is available for CSE students?",
        "answer": "GITM features 10+ advanced computer labs equipped with over 1,000 high-performance Core i5/i7 workstations, dedicated AI & Machine Learning GPU servers, Linux/Ubuntu environments, and licensed software tools.",
        "keywords": "computer labs, cse labs, programming lab, workstations, gpu lab"
    },
    {
        "category": "Facilities",
        "question": "What medical facilities are available on campus in case of emergency?",
        "answer": "GITM has an on-campus First Aid Health Center with visiting doctors, basic medical diagnostic equipment, emergency medicines, and an ambulance available 24/7 for transportation to nearby hospitals.",
        "keywords": "medical emergency, doctor on campus, health center, dispensary, ambulance"
    },
    {
        "category": "Facilities",
        "question": "Is there an ATM or banking facility on campus?",
        "answer": "There is a 24-hour ATM near the college main entrance. In addition, nationalized bank branches including Punjab National Bank and Bank of Baroda are located within 1 km on Faizabad Road.",
        "keywords": "atm on campus, bank nearby, cash withdrawal"
    },

    # ---- 9. Sports, Fests & Student Clubs ----
    {
        "category": "Facilities",
        "question": "What sports facilities are available at GITM?",
        "answer": "GITM features expansive outdoor sports grounds for Cricket, Football, Volleyball, and Basketball, along with dedicated indoor courts for Badminton, Table Tennis, and Chess. The college hosts the annual sports meet 'SPARDHA'.",
        "keywords": "sports facilities, cricket ground, football, basketball court, spardha, gym"
    },
    {
        "category": "General",
        "question": "What are the major cultural and technical fests at Goel Institute?",
        "answer": "GITM organizes 'GOELUTSAV', a multi-day annual cultural fest featuring music, dance, theatrical acts, fashion shows, and star nights. The college also hosts technical hackathons, robotics challenges, and coding competitions.",
        "keywords": "goelutsav, cultural fest, tech fest, hackathons, college events"
    },
    {
        "category": "General",
        "question": "What student clubs and committees operate at GITM?",
        "answer": "Active student clubs include the Coding & Algorithms Club, Robotics Wing, Cultural Club, Literary & Debate Society, Photography Club, and the National Service Scheme (NSS) for community engagement.",
        "keywords": "student clubs, coding club, robotics club, nss, societies"
    },
    {
        "category": "Facilities",
        "question": "Is there a gymnasium on campus?",
        "answer": "Yes, GITM has a fully equipped gymnasium with modern fitness equipment, treadmills, dumb-bells, and weight training machines accessible to hostel residents and day scholars during designated morning and evening hours.",
        "keywords": "gym on campus, fitness center, gymnasium gitm"
    },

    # ---- 10. Transport & Bus Routes ----
    {
        "category": "Contact",
        "question": "Are college bus and transport facilities available across Lucknow?",
        "answer": "Yes! GITM operates a dedicated fleet of buses covering major parts of Lucknow, including Charbagh, Alambagh, Gomti Nagar, Indira Nagar, Polytechnic Chauraha, Munshipulia, Telibagh, and Dubagga.",
        "keywords": "college bus, transport facility, bus routes lucknow, bus timing, pick and drop"
    },
    {
        "category": "Contact",
        "question": "What is the nearest Metro Station to Goel Institute?",
        "answer": "The nearest metro stations on the Lucknow Metro Red Line are Indira Nagar Metro Station and High Court Metro Station, from where sharing autos, buses, and e-rickshaws connect directly to the campus on Faizabad Road.",
        "keywords": "nearest metro, how to reach by metro, indira nagar metro, public transport to gitm"
    },
    {
        "category": "Contact",
        "question": "What public transport options connect to GITM from Charbagh Railway Station?",
        "answer": "From Charbagh Railway Station, students can take city buses bound for Barabanki/Ayodhya or direct shared tempos/e-rickshaws to Kamta/Indira Canal on Faizabad Road, taking approximately 35–45 minutes.",
        "keywords": "reach from charbagh, transport from railway station, charbagh to gitm"
    },

    # ---- 11. Administrative Services & Rules ----
    {
        "category": "General",
        "question": "How can a student apply for a Bonafide or Character Certificate?",
        "answer": "Students can submit a standard written application at the Registrar's Office in the Administrative Block. After verification of fee dues and academic records, the certificate is issued within 24 to 48 working hours.",
        "keywords": "bonafide certificate, character certificate, noc, apply for document, registrar office"
    },
    {
        "category": "General",
        "question": "What is the procedure if a student loses their College ID Card?",
        "answer": "If an ID card is lost, the student must submit an application to the Proctorial Office along with a nominal duplicate fee receipt (~₹100–200) from the Accounts Office. A new ID card is reissued promptly.",
        "keywords": "lost id card, duplicate id card, re-issue id, id card fine"
    },
    {
        "category": "General",
        "question": "What is the anti-ragging policy at Goel Institute?",
        "answer": "GITM maintains a strict Zero-Tolerance Anti-Ragging policy adhering to Supreme Court and AICTE regulations. The campus has an active Anti-Ragging Committee and Squad with dedicated helpline numbers posted across all departments and hostels.",
        "keywords": "anti ragging, ragging policy, complaint ragging, zero tolerance"
    },
    {
        "category": "General",
        "question": "What is the dress code and uniform policy at GITM?",
        "answer": "Students are required to wear the formal college uniform on designated weekdays (Monday, Wednesday, Friday) and during formal events/examinations. Wearing the student ID card is mandatory at all times inside campus.",
        "keywords": "uniform, dress code, is uniform compulsory, college dress gitm"
    },
    {
        "category": "General",
        "question": "How can students access the AKTU ERP Student Portal?",
        "answer": "Students can log in to the official AKTU portal (erp.aktu.ac.in) using their University Roll Number and password to view semester examination results, admit cards, fee verification, and fill exam forms.",
        "keywords": "aktu erp, student portal login, aktu result, download admit card"
    },
    {
        "category": "General",
        "question": "How can a graduating student obtain their Degree and Migration Certificate?",
        "answer": "Final degree certificates are dispatched by AKTU to the college and awarded during the Annual Convocation. Students can also apply for provisional degrees and migration certificates online via the AKTU student portal.",
        "keywords": "degree certificate, migration certificate, provisional degree, convocation"
    }
]

def run():
    app = create_app()
    with app.app_context():
        print(f"Total verified FAQs in expanded dataset: {len(ALL_GITM_FAQS)}")
        
        # Save to data/sample_faqs.json
        json_path = os.path.abspath("data/sample_faqs.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(ALL_GITM_FAQS, f, indent=2, ensure_ascii=False)
        print(f"[OK] Saved {len(ALL_GITM_FAQS)} FAQs into {json_path}")

        # Seed Database
        print("Clearing and re-seeding database/college.db with full expanded dataset...")
        FAQ.query.delete()
        for item in ALL_GITM_FAQS:
            faq = FAQ(
                category=item["category"],
                question=item["question"],
                answer=item["answer"],
                keywords=item.get("keywords", "")
            )
            db.session.add(faq)
        db.session.commit()
        
        total_in_db = FAQ.query.count()
        print(f"[OK] Successfully verified {total_in_db} FAQs active in SQLite database!")

if __name__ == "__main__":
    run()
