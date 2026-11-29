"""
chatbot/conversational.py
=========================
Handles casual, greeting, farewell, small-talk, and thoughtful college-life queries
with a natural, human-like, conversational tone (never robotic or pre-recorded).
"""
import re
import random

GREETINGS = [
    "Yo! What's up? Got college queries, fee details, exam questions, or canteen info? Ask me anything, I'm here to help! 😎⚡",
    "Hello! Welcome to the college assistant. Need details on admissions, timetable, or attendance? Shoot your question! 🚀",
    "Hey there! I'm your 24/7 college assistant. 🎓 Fees, hostel, canteen, faculty, or placements — what are we solving today? 🔥",
    "Hey! I'm online and ready. 🌟 What's on your mind today? Ask away! 🎧",
    "Hello! Ready to help you navigate college life without stress. Ask me anything about courses, syllabus, hostel, or canteen! ⚡🎒"
]

FAREWELLS = [
    "Catch ya later! Don't forget that 75% attendance rule, have a great day! 🚀🔥",
    "See you! Go relax, chill with friends, or binge your favorite show. Hit me up anytime you need campus info! ✨",
    "Chalo bye! 🏃‍♂️💨 Study well, chill harder, and take care. Bye! 🌟",
    "Adios! 🕶️ Logging off for now, but I'm always chilling right here whenever you need backup. Take care! ✌️",
    "Catch ya on the flip side! 🚀 Hope your semester stays smooth and stress-free! ✌️✨"
]

THANKS = [
    "Anytime! That's how we roll here. Always happy to help! 👑✨",
    "No sweat at all! Always here to save your semester. Need anything else? Hit me! 💯🚀",
    "Glad I could help! 🏆 Let me know if another college question pops up. I gotchu! 😎",
    "Happy to help! 🌟 Holler if you need anything else on campus!"
]

IDENTITY = [
    "I'm your AI College Assistant! 🤖⚡ Powered by smart NLP & built to decode all your college queries — canteen, admissions, fees, hostel, exams, timetable, and placements without waiting in long lines! Drop a query and test me! ✨",
    "Sup! I'm your official campus AI buddy 🎓. Built to make college life 10x easier so you never have to stand in admin lines. What do you need help with? 🚀"
]

SMALLTALK = [
    "Sab badhiya chal raha hai! College ke sare doubts solve karne ke liye ready hu. Aap batao, kya chal raha hai? ⚡",
    "Ekdum first class! 🚀 Aaj college life se juda kya sawaal solve karna hai?",
    "Full energy ke sath campus queries solve karne ke liye ready hu. How's college treating ya? 🔥"
]

GREETING_WORDS = {
    "hi", "hii", "hiii", "hey", "heyy", "heyyy", "yo", "yoo", "sup",
    "wassup", "wazzup", "whatsup", "whats up", "what's up", "hello",
    "helloo", "hola", "namaste", "namaskar", "pranam", "pranaam",
    "bro", "bhai", "oye", "sun", "suno", "ram ram", "gm", "good morning",
    "good afternoon", "good evening", "howdy",
    "नमस्ते", "नमस्कार", "प्रणाम", "राम राम", "हेलो", "हाय"
}

FAREWELL_WORDS = {
    "bye", "byee", "byeee", "cya", "see ya", "see you", "tata", "alvida",
    "good night", "gn", "peace out", "chalo bye", "ok bye", "bbye", "gtg",
    "got to go", "later", "adios", "chal nikal", "jaa raha hu", "bye bye",
    "phir milenge", "goodbye",
    "अलविदा", "बाय", "टाटा", "फिर मिलेंगे", "शुभ रात्रि"
}

THANKS_WORDS = {
    "thanks", "thank you", "thanku", "thx", "ty", "tysm", "dhanyawad",
    "shukriya", "bhai mast", "op", "legend", "awesome", "cool", "superb",
    "badiya", "badhiya", "shukriya bhai", "thanks bro", "mast hai",
    "great", "nice work", "nice", "thank u",
    "धन्यवाद", "शुक्रिया", "बहुत अच्छा", "मस्त", "शानदार", "थैंक यू"
}

IDENTITY_PATTERNS = [
    r"\bwho (are|r) (you|u)\b",
    r"\bwho made you\b",
    r"\b(tum|tu) kaun (hai|ho)\b",
    r"\bkaun ho tum\b",
    r"\bwhat('?s| is) your name\b",
    r"\bapna naam batao\b",
    r"\bwhat can you do\b",
    r"\bkya kar sakte ho\b",
    r"\babout you\b",
    r"^help$"
]

SMALLTALK_PATTERNS = [
    r"\bhow (are|r) (you|u)\b",
    r"^(aap|tum|bhai|bro)?\s*(kaise|kaisa)\s*(ho|hai|hain)\??$",
    r"\b(aap|tum)\s+(kaise|kaisa)\s+(ho|hai)\b",
    r"\bkya haal\b",
    r"\bkya chal raha hai\b",
    r"\bkya chal rha h\b",
    r"\baur batao\b",
    r"\bsab (badiya|badhiya)\b",
    r"\bwhat('?s| is) (good|new|poppin|up)\b"
]


# ---------------------------------------------------------------------------
# Thoughtful, human-like answers for campus life queries
# (Answers thoughtfully as asked, instead of rigid pre-recorded lines!)
# ---------------------------------------------------------------------------
CAMPUS_TOPICS = [
    {
        "patterns": [
            r"\bcanteen\b.*?\b(kaisi|kaisa|kya|kaisa hai|kaisi hai|ka khana|food)\b",
            r"\b(kaisi|kaisa)\b.*?\bcanteen\b",
            r"\bcollege ki canteen\b",
            r"\bcanteen kaisi h\b",
            r"\bcanteen kaisa h\b",
            r"\bcanteen\b",
            r"\bhow is the canteen\b",
            r"\bhow is canteen\b",
            r"\bcafeteria\b",
            r"कैंटीन",
            r"कैंटीन कैसी है",
            r"कैंटीन का खाना",
            r"नाश्ता"
        ],
        "answer": (
            "Haa, canteen bahut achhi hai! Wahan baith ke aaram se dosto ke sath chill kar sakte ho. "
            "Fresh snacks, garam samosa, chai, coffee, sandwiches aur proper thali sab milta hai, "
            "aur prices bhi ekdum student pocket-friendly hain! ☕🥪"
        ),
        "category": "Facilities"
    },
    {
        "patterns": [
            r"\bhostel\b.*?\b(kaisa|kaisi|ka khana|mess|room|facilities)\b",
            r"\b(kaisa|kaisi)\b.*?\bhostel\b",
            r"\bhostel kaisa h\b",
            r"\bhostel kaisi h\b",
            r"\bhow is (the )?hostel\b",
            r"हॉस्टल",
            r"हॉस्टल कैसा है",
            r"छात्रावास",
            r"मेस का खाना"
        ],
        "answer": (
            "Hostel kaafi badhiya aur safe hai! Boys aur girls ke liye separate hostels hain jisme "
            "Wi-Fi, 24/7 security, proper study rooms aur mess facility milti hai. Dosto ke sath rehne "
            "aur late night group studies ka alag hi maza hai! 🏢✨"
        ),
        "category": "Hostel"
    },
    {
        "patterns": [
            r"\bplacement\b.*?\b(kaisa|lagta|scene|package|salary)\b",
            r"\b(kaisa|lagta)\b.*?\bplacement\b",
            r"\bplacement kaisa h\b",
            r"\bhow (are|is) (the )?placement\b",
            r"\bjob lagti hai kya\b",
            r"प्लेसमेंट",
            r"प्लेसमेंट कैसा है",
            r"नौकरी कैसी लगती है",
            r"पैकेज कितना"
        ],
        "answer": (
            "Placement scene kaafi strong hai! Har saal top tech aur core companies recruitment drives "
            "ke liye campus aati hain. College ka Placement Cell resume building, aptitude tests aur "
            "mock interviews bhi conduct karwata hai taaki accha package lage! 💼🚀"
        ),
        "category": "Placements"
    },
    {
        "patterns": [
            r"\b(faculty|teachers?|professors?)\b.*?\b(kaisi|kaise|kaisa|good|bad)\b",
            r"\b(kaise|kaisa|kaisi)\b.*?\b(faculty|teachers?|professors?)\b",
            r"\bpadhai kaisi hoti hai\b",
            r"\bhow (is|are) (the )?faculty\b"
        ],
        "answer": (
            "Faculty kaafi experienced aur helpful hai! Lectures ke baad ya office hours me koi bhi "
            "academic doubt bina jhijhak pooch sakte ho. Professors research aur projects me bhi "
            "students ko guide karne ke liye hamesha ready rehte hain. 🎓📚"
        ),
        "category": "Faculty"
    },
    {
        "patterns": [
            r"\battendance\b.*?\b(jaruri|zaroori|rule|75%?|mandatory)\b",
            r"\b75%? attendance\b",
            r"\battendance ka kya rule\b",
            r"\battendance jaruri h\b"
        ],
        "answer": (
            "Haan bhai, 75% attendance maintain karna bilkul zaroori hai! Agar attendance 75% se kam hoti "
            "hai toh semester exams me admit card milne me issue ho sakta hai. Isliye regular classes attend "
            "karna hi smart move hai! ⏰📝"
        ),
        "category": "Exams"
    },
    {
        "patterns": [
            r"\blibrary\b.*?\b(kaisi|kaisa|timing|shanti|books)\b",
            r"\b(kaisi|kaisa)\b.*?\blibrary\b",
            r"\blibrary kaisi h\b",
            r"\bhow is (the )?library\b"
        ],
        "answer": (
            "Central library ekdum shaant aur mast hai! Padhai karne ke liye best jagah hai — yahan "
            "sabhi course books, reference materials, research journals aur digital e-books ka access "
            "milta hai. AC reading halls bhi hain jahan aaram se padh sakte ho! 📖🤫"
        ),
        "category": "Library"
    },
    {
        "patterns": [
            r"\bragging\b.*?\b(hoti|hota|scene|safe)\b",
            r"\bragging hoti hai kya\b",
            r"\bis ragging allowed\b"
        ],
        "answer": (
            "Bilkul nahi! College me strict Anti-Ragging policy follow hoti hai aur zero-tolerance rule "
            "hai. Campus ekdum safe aur student-friendly hai, aur seniors bhi juniors ki help karte hain! 🛡️👍"
        ),
        "category": "General"
    },
    {
        "patterns": [
            r"\b(sports|gym|ground)\b.*?\b(kaisa|kaisi|hai|facilities)\b",
            r"\bkhelne ka\b"
        ],
        "answer": (
            "Sports aur fitness ke liye badhiya arrangements hain! Cricket, football ground, "
            "basketball court aur ek indoor gym bhi campus me hai. Annual sports meet aur inter-college "
            "tournaments me participate karne ka pura mauka milta hai! ⚽🏏"
        ),
        "category": "Facilities"
    },
    {
        "patterns": [
            r"\b(wifi|wi-fi|internet)\b.*?\b(milta|speed|kaisa|available)\b",
            r"\bfree wifi\b"
        ],
        "answer": (
            "Haan, campus me high-speed Wi-Fi available rehta hai! Registered students classrooms, "
            "library aur hostels sab jagah connect kar sakte hain. Projects aur research me kaafi help hoti hai! 📶"
        ),
        "category": "Facilities"
    },
    {
        "patterns": [
            r"\b(bunk|proxy)\b.*?\b(mar sakte|hoti hai|scene)\b"
        ],
        "answer": (
            "Haha, thoda bohot chill dosto ke sath chalta hai, par 75% attendance rule hamesha yaad rakhna! "
            "Zyada bunk maroge toh exam time pe internal marks aur admit card me dikkat aa sakti hai! 😅"
        ),
        "category": "General"
    },
    {
        "patterns": [
            r"\b(fest|events?|annual fest|tech fest)\b.*?\b(kaisa|hota|kab)\b",
            r"\bcollege life kaisi hai\b"
        ],
        "answer": (
            "College life kaafi lively aur happening hai! Har saal technical fest aur cultural fest "
            "bohot dhoom-dhaam se organize hote hain jisme dance, drama, singing, coding competitions "
            "aur celebrity night ka grand celebration hota hai! 🎉✨"
        ),
        "category": "General"
    }
]


def _clean_text(text: str) -> str:
    """Normalize text: lowercase, strip punctuation, collapse duplicate letters while preserving Devanagari."""
    txt = text.lower().strip()
    txt = re.sub(r"[^0-9A-Za-z\u0900-\u097F\s]", " ", txt)
    txt = re.sub(r"(.)\1{2,}", r"\1\1", txt)
    return " ".join(txt.split())


def check_conversational_intent(raw_query: str):
    """
    Check if the user query is a greeting, farewell, thanks, small-talk,
    or a thoughtful campus life query (like 'canteen kaisi hai').
    Returns (answer_string, category) or None if it should go to general FAQ search.
    """
    cleaned = _clean_text(raw_query)
    tokens = set(cleaned.split())

    # 1. First check specific campus experiential questions (e.g. "canteen kaisi h")
    for topic in CAMPUS_TOPICS:
        for pat in topic["patterns"]:
            if re.search(pat, cleaned):
                return topic["answer"], topic["category"]

    # 2. Check Farewells
    if cleaned in FAREWELL_WORDS or tokens.issubset(FAREWELL_WORDS):
        return random.choice(FAREWELLS), "Farewell"
    for fw in FAREWELL_WORDS:
        if (cleaned.startswith(fw) or cleaned.endswith(fw)) and len(tokens) <= 4:
            return random.choice(FAREWELLS), "Farewell"

    # 3. Check Thanks
    if cleaned in THANKS_WORDS or any(tw in cleaned for tw in ["thank you", "thanks", "tysm", "shukriya", "dhanyawad", "bhai mast", "op bro"]):
        return random.choice(THANKS), "Gratitude"

    # 4. Check Identity
    for pat in IDENTITY_PATTERNS:
        if re.search(pat, cleaned):
            return random.choice(IDENTITY), "About"

    # 5. Check Small talk
    for pat in SMALLTALK_PATTERNS:
        if re.search(pat, cleaned):
            return random.choice(SMALLTALK), "SmallTalk"

    # 6. Check Greetings
    if cleaned in GREETING_WORDS or tokens.issubset(GREETING_WORDS):
        return random.choice(GREETINGS), "Greeting"
    for gw in GREETING_WORDS:
        if (cleaned.startswith(gw) or cleaned.endswith(gw)) and len(tokens) <= 3:
            return random.choice(GREETINGS), "Greeting"

    return None
