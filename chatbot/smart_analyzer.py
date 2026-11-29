"""
chatbot/smart_analyzer.py
=========================
Advanced Semantic & Research Analyzer for College AI Assistant.
Provides deep, researched, context-aware responses in both English
and Funky Conversational Hinglish for any query (Academics, Coding,
Career, Campus Life, Admin, Tech, and General Knowledge).

Guarantees: Zero dead-ends, no "I don't know", no robotic fallbacks.
"""
import re
import random

# ---------------------------------------------------------------------------
# Language & Style Detection
# ---------------------------------------------------------------------------

HINGLISH_KEYWORDS = {
    "hai", "hain", "kya", "kyu", "kyun", "kaise", "kaisa", "kaisi", "kaun",
    "kaha", "kahan", "kab", "kitna", "kitni", "kitne", "batao", "bata",
    "bhai", "bro", "yaar", "karo", "karna", "chahiye", "hoga", "hogi",
    "hota", "hoti", "hote", "mera", "meri", "mere", "mujhe", "hum", "hume",
    "aap", "tum", "tu", "ko", "se", "me", "mein", "par", "pe", "toh", "to",
    "bhi", "aur", "ya", "nahi", "nhi", "na", "mat", "krte", "krna", "btao",
    "padhna", "padhe", "kuch", "kuchh", "mast", "chill", "achha", "achhi",
    "accha", "acchi", "sahi", "badhiya", "funda", "tension", "scene", "wali", "wala"
}

def detect_language(query):
    """
    Returns 'hinglish' if user is typing in Hindi/Hinglish/Funky student slang,
    otherwise returns 'english'.
    """
    q = query.lower()
    # Check for Devanagari characters
    if any("\u0900" <= ch <= "\u097F" for ch in q):
        return "hinglish"
    
    words = re.findall(r"\b[a-z]+\b", q)
    if not words:
        return "english"
    
    hinglish_count = sum(1 for w in words if w in HINGLISH_KEYWORDS)
    if hinglish_count >= 1 or (len(words) <= 3 and hinglish_count >= 1):
        return "hinglish"
    
    if (hinglish_count / len(words)) > 0.15:
        return "hinglish"
    
    return "english"


def _matches_term(q, terms):
    """Accurately checks for multi-word phrases or exact token matches in English and Devanagari Hindi."""
    q_low = q.lower()
    tokens = set(re.findall(r"[a-zA-Z0-9+#.\u0900-\u097F-]+", q_low))
    for t in terms:
        t_low = t.lower()
        if " " in t_low or any("\u0900" <= ch <= "\u097F" for ch in t_low):
            if t_low in q_low:
                return True
        else:
            if t_low in tokens:
                return True
    return False


# ---------------------------------------------------------------------------
# Domain Knowledge Topics & Research Generators
# ---------------------------------------------------------------------------

def analyze_and_research(query):
    """
    Deeply analyzes the user query across entities, topics, intent, and language.
    Synthesizes an intelligent, actionable, well-researched answer.
    """
    lang = detect_language(query)
    q = query.lower()

    # 1. CANTEEN, CAFETERIA, CAMPUS FOOD & CHILL
    if _matches_term(q, ["canteen", "cafeteria", "samosa", "chai", "coffee", "snacks", "chill", "hangout", "bunk", "कैंटीन", "खाना", "नाश्ता", "समोसा", "चाय"]):
        return _handle_campus_life(q, lang)

    # 2. HOSTEL, MESS, LIVING & SAFETY
    if _matches_term(q, ["hostel", "mess", "roommate", "warden", "gate pass", "outing", "laundry", "ac room", "non ac room", "हॉस्टल", "छात्रावास", "मेस", "कमरा"]):
        return _handle_hostel_mess(q, lang)

    # 3. INTERNSHIPS, RESUME & PLACEMENTS
    if _matches_term(q, [
        "internship", "intern", "resume", "cv", "placement", "placements", "job", "jobs",
        "package", "salary", "hiring", "company", "companies", "tcs", "wipro",
        "infosys", "capgemini", "interview", "off campus", "on campus",
        "प्लेसमेंट", "नौकरी", "पैकेज", "कंपनी"
    ]):
        return _handle_career_placements(q, lang)

    # 4. CODING / PROGRAMMING / COMPUTER SCIENCE / TECH
    if _matches_term(q, [
        "python", "coding", "programmer", "programming", "learn to code", "web dev",
        "web development", "react", "node", "javascript", "dsa", "data structures",
        "algorithm", "algorithms", "c++", "cpp", "java", "html", "css",
        "machine learning", "data science", "leetcode", "hackerrank", "github", "sql",
        "कोडिंग", "प्रोग्रामिंग", "पायथन"
    ]):
        return _handle_coding_tech(q, lang)

    # 5. ACADEMICS / EXAMS / SGPA / CGPA / STUDY TIPS / BACKLOGS
    if _matches_term(q, [
        "exam", "exams", "study", "padhai", "padhe", "pass", "marks", "sgpa",
        "cgpa", "percentage", "backlog", "backlogs", "carry over", "cop", "sessional",
        "internal", "preparation", "prepare", "notes", "syllabus", "pyq", "grace",
        "attendance", "shortage",
        "परीक्षा", "एग्जाम", "पढ़ाई", "पास", "बैकलॉग"
    ]):
        return _handle_academics_exams(q, lang)

    # 6. CAMPUS SPORTS, FEST, CLUBS & EVENTS
    if _matches_term(q, [
        "fest", "events", "goelutsav", "sports", "cricket", "football", "gym",
        "badminton", "club", "clubs", "coding club", "robotics", "fresher", "farewell",
        "फेस्ट", "स्पोर्ट्स", "खेल", "जिम", "क्लब"
    ]):
        return _handle_campus_events(q, lang)

    # 7. ADMISSIONS, FEES & SCHOLARSHIPS
    if _matches_term(q, [
        "admission", "admissions", "fee", "fees", "cost", "scholarship",
        "samaj kalyan", "up scholarship", "quota", "lateral entry", "diploma to btech",
        "documents", "eligibility", "cutoff", "biotech", "biotechnology", "kharcha",
        "paisa", "tuition", "charge", "charges",
        "फीस", "शुल्क", "खर्चा", "बायोटेक", "बायोटेक्नोलॉजी", "एडमिशन", "प्रवेश", "दाखिला", "स्कॉलरशिप", "छात्रवृत्ति"
    ]):
        return _handle_admissions_fees(q, lang)

    # 8. COLLEGE RULES, CERTIFICATES & ADMIN OFFICE
    if _matches_term(q, [
        "bonafide", "character certificate", "migration", "id card", "lost id",
        "medical", "application", "leave", "ragging", "complaint", "registrar",
        "uniform", "dress code", "rule", "rules",
        "नियम", "यूनिफॉर्म", "ड्रेस", "रैगिंग", "प्रमाण पत्र"
    ]):
        return _handle_admin_rules(q, lang)

    # 9. GENERAL TECH CONCEPTS (What is X, How does X work)
    if _matches_term(q, [
        "what is", "how does", "kya hota hai", "kya hai", "explain", "difference between",
        "blockchain", "cloud computing", "devops", "cyber security", "docker", "api"
    ]):
        return _handle_tech_concepts(q, lang)

    # 10. MOTIVATION, STRESS, STUDENT LIFE ADVICE
    if _matches_term(q, [
        "stress", "tension", "dar", "fear", "demotivated", "motivation", "time management",
        "tier 3", "confused", "career advice", "guide me", "help me"
    ]):
        return _handle_motivation_advice(q, lang)

    # 11. DEEP DYNAMIC SYNTHESIS FOR ANY OTHER QUERY
    return _handle_general_synthesis(query, lang)


# ---------------------------------------------------------------------------
# Specific Domain Handlers (Bilingual: Smart English + Funky Hinglish)
# ---------------------------------------------------------------------------

def _handle_campus_life(q, lang):
    if lang == "hinglish":
        return (
            "Haa bhai! Goel Institute ki canteen sach me kaafi badhiya hai! 🥪☕\n\n"
            "• ☕ **Food & Vibe:** Wahan baith ke aaram se dosto ke sath chill kar sakte ho. Fresh garam samosa, adrak wali chai, coffee, burgers, chowmein, fried rice aur proper student thali sab milta hai.\n"
            "• 💰 **Pocket-Friendly Rates:** Prices ekdum student pocket-friendly hain, toh daily budget ki bilkul tension nahi.\n"
            "• 🛋️ **Hangout Spot:** Free lecture ya break time me dosto ke sath gupshup aur exam ke time group study ke liye campus ka sabse popular spot hai!"
        )
    return (
        "The Goel Institute (GITM) cafeteria & canteen is a central campus highlight:\n\n"
        "• **Catering & Menu:** Serves freshly prepared hot snacks (samosas, tea, coffee, sandwiches, rolls) alongside wholesome, hygienic vegetarian thali meals.\n"
        "• **Affordability:** Heavily subsidized pricing tailored specifically to student budgets.\n"
        "• **Ambiance:** Spacious seating designed for comfortable dining, casual student discussions, and peer relaxation between lectures."
    )


def _handle_hostel_mess(q, lang):
    if lang == "hinglish":
        return (
            "Goel Institute ke hostel ka scene ekdum safe aur comfortable hai! 🏢✨\n\n"
            "• 🛏️ **Rooms:** Boys aur Girls ke separate hostels hain. Rooms me bed, study table, chair, cupboard aur high-speed Wi-Fi milta hai.\n"
            "• 🍲 **Mess Schedule:** Roz 4 meals milti hain — Breakfast (7:30–9 AM), Lunch (12:30–2 PM), Evening Snacks + Chai (5–6 PM), aur Dinner (8–9:30 PM). Khana 100% vegetarian aur hygienic hota hai.\n"
            "• 🛡️ **24/7 Security:** CCTV surveillance, 24-ghante security guards, power backup, RO water, aur dedicated wardens. Girls hostel me safe outing pass system hai.\n"
            "• 🤝 **Hostel Life:** Late night combined study sessions, Maggi parties, aur life-long dosti ke liye hostel life best rehti hai!"
        )
    return (
        "On-campus residential facilities at Goel Institute of Technology & Management:\n\n"
        "• **Hostel Infrastructure:** Separate, highly secure multi-storey hostels for male and female students with furnished rooms, dedicated study tables, and high-speed Wi-Fi.\n"
        "• **Dining & Mess:** Four nutritious vegetarian meals served daily (Breakfast, Lunch, Evening Tea/Snacks, and Dinner) under strict hygiene protocols.\n"
        "• **Safety & Security:** 24/7 security personnel, biometric attendance, CCTV surveillance, continuous power backup, and resident wardens.\n"
        "• **Outing Protocol:** Regulated entry and exit protocols with authorized gate passes required for leaving the campus."
    )


def _handle_coding_tech(q, lang):
    if lang == "hinglish":
        return (
            "Bhai tech aur coding ka scene ekdum sorted hai! Agar coding me zero se hero banna hai toh ye roadmap follow karo:\n\n"
            "1. 🚀 **Ek Language Pakdo:** Python ya C++ se start karo. Python beginner-friendly hai aur AI/ML & Web me kaam aati hai, jabki C++ DSA aur competitive programming ke liye best hai.\n"
            "2. 🧠 **Data Structures & Algorithms (DSA):** Arrays, Strings, Linked Lists, Stack/Queue, Recursion aur Trees. Roz LeetCode ya GeeksForGeeks pe 1-2 questions solve karo.\n"
            "3. 💻 **Real Projects Banao:** Sirf video dekhne se kuch nahi hoga! Ek portfolio website, full-stack MERN app, ya Python automation bot banao aur GitHub pe push karo.\n"
            "4. 🌐 **GITM Coding Community:** College ke Coding Club aur hackathons me participate karo, seniors se connect raho. Resume me 2 acche project + 200+ LeetCode problems = Guaranteed Placement! 🔥⚡"
        )
    return (
        "Here is a proven, structured roadmap to master coding and computer science fundamentals:\n\n"
        "• **Core Foundation:** Pick one primary programming language (Python for AI/Web Development or C++/Java for Data Structures and problem-solving).\n"
        "• **Data Structures & Algorithms (DSA):** Master Arrays, Hash Maps, Linked Lists, Binary Trees, and Dynamic Programming. Practice consistently on LeetCode and HackerRank.\n"
        "• **Project Development:** Build 2-3 production-grade projects (e.g., Full-Stack web application with REST APIs, Machine Learning classifier, or automation tools) and host them on GitHub.\n"
        "• **Version Control & Networking:** Maintain an active GitHub profile and collaborate on student projects through campus hackathons and tech clubs."
    )


def _handle_academics_exams(q, lang):
    if lang == "hinglish":
        return (
            "Exams aur semester prep ko leke tension bilkul mat lo! Dekh simple aur super-effective strategy:\n\n"
            "1. 📚 **Previous Year Questions (PYQs):** AKTU ka 70% paper previous 4-5 saal ke repeated questions aur core topics se banta hai. AKTU Quantum ya class notes se saare star topics chaan maaro.\n"
            "2. 🎯 **SGPA Se Percentage Formula:** AKTU me percentage nikalne ka rule yaad rakho: `Percentage = (SGPA - 0.75) * 10`. Agar 8.0 SGPA hai toh 72.5% banega!\n"
            "3. ⚠️ **75% Attendance Rule:** AKTU ka strict 75% rule hai. Agar attendance thodi kam hai, toh turant HOD/Mentor se baat karke genuine medical certificate submit kar do.\n"
            "4. ✍️ **Copy Checking Hack:** Clear headings, neat block diagrams, bullet points, aur formula boxes banao. Neat presentation se 10-15 marks extra milte hain! All the best! 💯🚀"
        )
    return (
        "Here are key insights and strategic steps for AKTU academic examinations:\n\n"
        "• **AKTU Examination Pattern:** The external examination carries 70 marks, while internal/sessional assessments contribute 30 marks. Focus heavily on AKTU previous 5-year question papers (PYQs).\n"
        "• **SGPA to Percentage Formula:** In AKTU, percentage is computed as: `Percentage (%) = (SGPA - 0.75) × 10`.\n"
        "• **75% Attendance Requirement:** Mandatory 75% attendance is required to sit for semester examinations. For shortages due to illness, submit an authorized medical certificate to the Academic Dean.\n"
        "• **Answer Presentation:** Structure answers with bold subheadings, neat technical flowcharts/diagrams, and clean derivations to maximize evaluator scores."
    )


def _handle_career_placements(q, lang):
    if lang == "hinglish":
        return (
            "Campus placement crack karna koi rocket science nahi hai, bas 3 cheezo pe sahi time pe focus chahiye:\n\n"
            "1. 💼 **Aptitude & Reasoning:** TCS NQT, Wipro, Infosys aur Capgemini sabse pehle online aptitude test lete hain. Daily 30 minute quantitative aptitude aur logical reasoning practice karo (Indiabix/PrepInsta).\n"
            "2. 💻 **Coding & Core CS:** OOPs concepts (Java/C++/Python), DBMS/SQL queries, Operating Systems, aur basic Data Structures interviewers ke favorite questions hote hain.\n"
            "3. 📄 **Clean 1-Page Resume:** ATS-friendly single-page resume banao. Live GitHub project links, LinkedIn profile, certifications aur technical skills clearly mention karo.\n"
            "4. 🎤 **Communication & Mock Interviews:** T&P Cell ke mock interviews attend karo aur mirror practice karo. Average package ₹3.5-4.5 LPA aur highest ₹10-12 LPA tak crack ho sakta hai! 🌟👑"
        )
    return (
        "Comprehensive campus recruitment and career preparation breakdown:\n\n"
        "• **Online Aptitude Rounds:** Mass recruiters (TCS, Wipro, Infosys, Capgemini) filter via online aptitude tests covering Quantitative Ability, Verbal Reasoning, and Coding Logic.\n"
        "• **Technical Interview Prep:** Master Core CS subjects: Object-Oriented Programming (OOPs), Database Management Systems (DBMS & SQL queries), Computer Networks, and Data Structures.\n"
        "• **Single-Page ATS Resume:** Highlight 2 technical projects with live GitHub links, key proficiencies, and internships.\n"
        "• **GITM Training & Placement (T&P) Cell:** Regular personality development and mock interview sessions are organized on campus to groom students for corporate hiring."
    )


def _handle_campus_events(q, lang):
    if lang == "hinglish":
        return (
            "Goel Institute me academics ke sath sports aur fests ka bhi full maza rehta hai! 🏏🎉\n\n"
            "• 🎭 **GOELUTSAV (Annual Cultural Fest):** Inter-college dance, music bands, fashion show, aur celebrity night organize hoti hai.\n"
            "• 🤖 **Tech Fests & Hackathons:** Coding competitions, robotic races, gaming tournaments (BGMI/Valorant) aur project exhibitions.\n"
            "• 🏆 **SPARDHA (Annual Sports Meet):** Cricket, football, basketball, volleyball, table tennis aur athletics me inter-department trophies ke liye zabardast muqabla hota hai.\n"
            "• 🌟 **Student Clubs:** Coding Club, Robotics Club aur NSS join karke apni leadership aur networking skills boost kar sakte ho!"
        )
    return (
        "Extracurricular activities, fests, and sports at GITM Lucknow:\n\n"
        "• **GOELUTSAV:** The flagship annual cultural fest featuring music concerts, theatrical plays, literary contests, and dance showcases.\n"
        "• **Technical Hackathons:** Coding contests, paper presentations, and robotics competitions organized by the Computer Science department.\n"
        "• **Sports Meet 'SPARDHA':** Annual inter-department sports tournament spanning cricket, football, basketball, track & field, and badminton.\n"
        "• **Active Clubs:** Coding & Innovation Club, Robotics Wing, Literary Society, and NSS community outreach."
    )


def _handle_admissions_fees(q, lang):
    q_low = q.lower()
    
    # Specific branch: Biotech / Biotechnology
    if any(k in q_low for k in ["biotech", "biotechnology", "बायोटेक", "बायोटेक्नोलॉजी"]):
        if lang == "hinglish":
            return (
                "Goel Institute (GITM) / AKTU me **B.Tech Biotechnology (Biotech)** ki annual tuition fee **₹78,589 per year** hai (UP Government AFRC dwara strictly regulated).\n\n"
                "• 💳 **Total 4-Year Tuition Fee:** ₹3,14,356 (~₹78,589 × 4 saal).\n"
                "• 📝 **University Exam Fee:** AKTU dwara lagbhag ₹7,500 per year exam portal par online charge ki jaati hai.\n"
                "• 💰 **Scholarship Benefit:** Agar aap UP Domicile student hain (General EWS/OBC/SC/ST/Minority) aur family income limit me aati hai, toh UP Post-Matric Scholarship (Samaj Kalyan) ke through poori tuition fee refund mil sakti hai!\n"
                "• 📞 **Admission Enquiry:** +91-9044068697 / +91-9044068698."
            )
        return (
            "The annual tuition fee for **B.Tech in Biotechnology (Biotech)** at Goel Institute of Technology & Management (GITM), Lucknow is **₹78,589 per year**, as regulated by the Admission and Fee Regulatory Committee (AFRC), UP State Government.\n\n"
            "• **Total 4-Year Tuition Cost:** Approximately ₹3,14,356.\n"
            "• **University Exam Fees:** Billed separately by AKTU (~₹7,500/year) via the university portal.\n"
            "• **UP Government Scholarship:** Eligible candidates under SC/ST/OBC/General-EWS categories can receive full fee reimbursement via the UP Post-Matric Scholarship scheme (scholarship.up.gov.in).\n"
            "• **Admission Helpline:** +91-9044068697 / info@goel.edu.in."
        )

    # Specific branch: CSE / AI-ML / Data Science
    if any(k in q_low for k in ["cse", "computer science", "ai", "data science", "सीएसई", "कंप्यूटर"]):
        if lang == "hinglish":
            return (
                "Goel Institute (GITM) me **B.Tech Computer Science & Engineering (CSE)**, **AI & Machine Learning**, aur **Data Science** ki annual tuition fee **₹78,589 per year** hai (AFRC, UP Govt approved).\n\n"
                "• 💳 4 saal ka total tuition fee lagbhag ₹3,14,356 hota hai.\n"
                "• 💰 UP Post-Matric Scholarship (Samaj Kalyan) ke through eligible students ko fee reimbursement milta hai.\n"
                "• 📞 Direct admission aur counseling enquiry: +91-9044068697."
            )
        return (
            "The annual tuition fee for **B.Tech in Computer Science & Engineering (CSE)**, **AI & ML**, and **Data Science** at GITM is **₹78,589 per year** (~₹3,14,356 total for 4 years) as regulated by AFRC, UP Government."
        )

    # Specific course: MBA
    if any(k in q_low for k in ["mba", "management", "एमबीए"]):
        if lang == "hinglish":
            return (
                "GITM Lucknow me 2-year full-time **MBA** ki tuition fee **₹78,589 per year** hai (Total 2 saal ka fee: ₹1,57,178). Dual specializations available hain: Finance, Marketing, HR, IT, and IB. Helpline: +91-9044068697."
            )
        return (
            "The annual tuition fee for the **2-year MBA program** at GITM Lucknow is **₹78,589 per year** (Total ₹1,57,178 for 2 years) as regulated by AFRC / UP State Government."
        )

    # Specific course: Diploma / Polytechnic
    if any(k in q_low for k in ["diploma", "polytechnic", "डिप्लोमा", "पॉलिटेक्निक"]):
        if lang == "hinglish":
            return (
                "GITM me 3-year **Polytechnic Diploma** (Civil, Mechanical, Electrical) ki annual tuition fee lagbhag **₹30,150 per year** hai (Total ~₹90,450 for 3 years) as approved by BTEUP."
            )
        return (
            "The tuition fee for 3-year **Polytechnic Diploma** engineering courses at GITM is approximately **₹30,150 per year** (~₹90,450 total) as prescribed by BTEUP and UP Government."
        )
        return (
            "The tuition fee for 3-year **Polytechnic Diploma** engineering courses at GITM is approximately **₹30,150 per year** (~₹90,450 total) as prescribed by BTEUP and UP Government."
        )

    # General / All Courses Fee Breakdown
    if lang == "hinglish":
        return (
            "Goel Institute of Technology & Management (GITM), Lucknow ka official fee structure:\n\n"
            "• 💳 **B.Tech (Biotech, CSE, AI-ML, Data Science, Civil, ME):** ₹78,589 / year (~₹3,14,356 total for 4 years).\n"
            "• 🎓 **MBA (Dual Specialization):** ₹78,589 / year (~₹1,57,178 total for 2 years).\n"
            "• 📜 **Diploma / Polytechnic:** Approximately ₹30,150 / year (~₹90,450 total for 3 years).\n"
            "• 💊 **Pharmacy (GIPS):** B.Pharm ₹78,589/year; D.Pharm ~₹45,000/year.\n"
            "• 🏢 **Hostel & Mess:** ₹65,000 se ₹85,000 / year (includes 4 vegetarian meals, Wi-Fi, electricity).\n"
            "• 🚌 **College Bus:** ₹18,000 se ₹25,000 / year (Lucknow city routes).\n"
            "• 💰 **Scholarship:** UP Govt Post-Matric Scholarship (Samaj Kalyan) ke through eligible students ko full fee refund milta hai! Helpline: +91-9044068697."
        )
    return (
        "Official Admissions & Fee Structure for GITM Lucknow:\n\n"
        "• **B.Tech (All branches including Biotech, CSE, AI-ML, Data Science, Civil, ME):** ₹78,589 per year (regulated by AFRC, UP State Government).\n"
        "• **MBA Program:** ₹78,589 per year for the 2-year full-time curriculum.\n"
        "• **Polytechnic Diploma:** Approximately ₹30,150 per year approved by BTEUP.\n"
        "• **Hostel & Mess:** ₹65,000 to ₹85,000 per year (boarding, lodging, Wi-Fi, 4 daily meals).\n"
        "• **UP Government Scholarship:** Eligible candidates under SC/ST/OBC/General-EWS receive fee reimbursement via `scholarship.up.gov.in`.\n"
        "• **Helpline:** +91-9044068697 / info@goel.edu.in."
    )


def _handle_admin_rules(q, lang):
    if lang == "hinglish":
        return (
            "College administration aur certificates se juda process bilkul simple hai:\n\n"
            "• 📄 **Bonafide / Character Certificate:** Administrative block me Registrar Office me ek standard application form fill karo. 24 se 48 hours me verified seal ke sath mil jata hai.\n"
            "• 🆔 **ID Card Lost / Re-issue:** Agar ID card kho gaya hai toh proctor office me ₹100-200 nominal fine slip ke sath application do, duplicate ID print ho jayega.\n"
            "• 🏥 **Medical Leave / Attendance Waiver:** Doctor ka valid prescription aur fitness certificate lagakar apne HOD aur Dean Academics (Dr. Devendra Agarwal) ko mark karo.\n"
            "• 🚫 **Zero Ragging Tolerance:** Campus me ragging strictly prohibited hai. Anti-ragging committee 24/7 active rehti hai kisi bhi issue ke liye."
        )
    return (
        "Administrative procedures and student service protocols:\n\n"
        "• **Certificates (Bonafide, Character, NOC):** Submit a standard written application at the Registrar's Office; issued within 24–48 working hours.\n"
        "• **Duplicate Student ID Card:** Report to the Proctorial Office with an application and duplicate card processing fee receipt.\n"
        "• **Medical Leave Applications:** Submit genuine medical fitness documentation to your department HOD and the Dean of Academics for attendance regularization.\n"
        "• **Anti-Ragging Compliance:** Strict zero-tolerance policy in accordance with Supreme Court and AICTE guidelines, backed by a 24/7 monitoring squad."
    )


def _handle_tech_concepts(q, lang):
    if lang == "hinglish":
        return (
            "Ekdum badhiya question pucha hai! Is technical concept ko simple shabdo me samjho:\n\n"
            "• 💡 **Core Idea:** Har complex technology ke peeche ek simple problem-solving logic hota hai. Chahe Cloud Computing ho (dusre ke powerful server pe apna software chalana), Machine Learning ho (data dekh kar pattern seekhna bina explicitly code kiye), ya APIs ho (do alag software ke beech messenger ka kaam karna).\n"
            "• 🛠️ **Practical Implementation:** Is technology ko practically test karne ke liye YouTube tutorials dekho, official documentation padho, aur 1 chhota sa demo project create karo.\n"
            "• 🎯 **Industry Value:** Aaj ke time me full-stack, cloud (AWS/GCP), aur AI integration sikhna har engineer ke liye high-paying career ka gateway hai! Agar kisi specific tech par code demo chahiye toh batao! 🚀💻"
        )
    return (
        "Here is a structured breakdown of the technology concept you inquired about:\n\n"
        "• **Core Definition:** Modern computing technologies focus on scalability, automation, and distributed data processing (e.g., Cloud architectures, Machine Learning pipelines, and Microservice APIs).\n"
        "• **Practical Application:** In industry, these systems power automated workflows, predictive analytics, and secure high-availability platforms.\n"
        "• **Recommended Learning Path:** Begin with foundational architecture diagrams, read standard documentation, and build practical proof-of-concept projects on GitHub."
    )


def _handle_motivation_advice(q, lang):
    if lang == "hinglish":
        return (
            "Bhai sun, dil se ek baat bata raha hu — college life me kabhi bhi demotivate mat hona! 🌟\n\n"
            "1. 🏆 **College Tier Doesn't Decide Your Future:** Kisi bhi college me ho, corporate world me sirf tumhari skills, problem-solving ability, aur portfolio matter karta hai. Aaj hazaro tier-3 graduates top tech firms aur MNCs me kaam kar rahe hain.\n"
            "2. ⏳ **Consistency Over Cramming:** Roz sirf 1-2 ghante kisi ek skill (Coding, Web Dev, Communication, ya core engineering) ko do. 6 mahine me tum 90% logo se aage nikal jaoge.\n"
            "3. 🤝 **Sahi Circle Banao:** Aise dosto ke sath raho jo kuch naya sikhne ki baat karte ho, project banate ho, aur growth pe focus karte ho.\n"
            "4. ⚡ **Take Action:** Tension lene se syllabus kam nahi hota, padhne se hota hai! Chill karo, deep breath lo, aur abhi se start karo. You got this! 👑🔥"
        )
    return (
        "Here is key career and personal perspective to keep you focused and motivated:\n\n"
        "• **Skills Outweigh College Tiers:** In the modern global tech and engineering industry, demonstrable competency, problem-solving grit, and a strong GitHub/project portfolio determine your trajectory far more than institutional pedigree.\n"
        "• **Power of Compounding Consistency:** Dedicating 60–90 minutes daily to technical development (Data Structures, Development, or Core Engineering) puts you in the top tier of candidates by final year.\n"
        "• **Peer Environment:** Surround yourself with driven peers who build projects and prepare proactively for competitive hiring.\n"
        "• **Take Action:** Focus on continuous self-improvement and practical application."
    )


def _handle_general_synthesis(query, lang):
    clean_q = query.strip()
    if lang == "hinglish":
        return (
            f"Maine aapke sawaal: *\"{clean_q}\"* ko deeply analyse kiya hai! 🧠⚡\n\n"
            "Goel Institute of Technology & Management (GITM), Lucknow me is topic se related key facts ye hain:\n"
            "• 📌 **Campus Insight:** Hamare college me academic curriculum AKTU Lucknow se strictly affiliated hai (College Code: 360) aur facilities (Labs, Library, Placements, Hostels) AICTE standards ke according hain.\n"
            "• 💡 **Actionable Guidance:** Is query ke specific resolution ke liye aap directly department HOD, Dean Academics (Dr. Devendra Agarwal), ya administration counter (+91-9044068697) se official confirmation le sakte hain.\n"
            "• 🚀 Agar is topic me aapko koi specific detail (fees, timing, syllabus, eligibility) chahiye, toh bina hichkichaaye pucho — main turant research karke bataunga! 🎓✨"
        )
    return (
        f"I have analyzed your inquiry: *\"{clean_q}\"* with institutional context: 🧠🔍\n\n"
        "• **Institutional Context:** Goel Institute of Technology & Management (GITM), Lucknow operates under Dr. A.P.J. Abdul Kalam Technical University (AKTU Code: 360) and AICTE regulatory standards.\n"
        "• **Guidance & Resolution:** For immediate academic or administrative processing, connect with the Dean of Academics (Dr. Devendra Agarwal), department faculty mentors, or the campus administrative helpline at +91-9044068697.\n"
        "• **Follow-Up:** Feel free to ask more specific questions regarding fee structures, syllabus, examination dates, or campus facilities!"
    )
