"""
nlp_engine.py
=============
NLP matching for the college FAQ chatbot.

Pipeline:
    raw query -> normalization -> TF-IDF + lexical overlap -> best FAQ
    -> confidence threshold -> fallback

The matcher is deliberately dependency-light. NLTK is optional; if its
language data is unavailable (for example on a fresh/offline machine), the
chatbot uses a built-in tokenizer/stemmer instead of trying to download data
at application startup.
"""
import re
import unicodedata

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------------------------------------------------------------------
# Optional NLTK support
# ---------------------------------------------------------------------------
_NLTK_READY = False
STOPWORDS = None
LEMMATIZER = None
word_tokenize = None

try:
    import nltk
    from nltk.corpus import stopwords as nltk_stopwords
    from nltk.stem import WordNetLemmatizer
    from nltk.tokenize import word_tokenize

    # Never download language data during app startup. Missing NLTK data is
    # normal on a new machine, and the built-in fallback below is sufficient.
    for _path in (
        "tokenizers/punkt",
        "tokenizers/punkt_tab",
        "corpora/stopwords",
        "corpora/wordnet",
        "corpora/omw-1.4",
    ):
        nltk.data.find(_path)

    STOPWORDS = set(nltk_stopwords.words("english"))
    LEMMATIZER = WordNetLemmatizer()
    _NLTK_READY = True
except Exception:
    STOPWORDS = {
        "a", "an", "the", "is", "are", "was", "were", "am", "be", "been",
        "being", "do", "does", "did", "of", "in", "on", "at", "to", "for",
        "and", "or", "but", "with", "about", "as", "i", "you", "your",
        "he", "she", "it", "its", "we", "they", "them", "their", "what",
        "which", "who", "whom", "this", "that", "these", "those", "how",
        "can", "could", "would", "should", "will", "shall", "there", "here",
        "from", "into", "than", "then", "so", "if", "my", "me", "have",
        "has", "had", "not", "no", "up", "out", "all", "any", "some", "when",
        "where", "why", "please", "also",
    }
    LEMMATIZER = None

# Common Hindi/Hinglish function words and intent words. These make queries
# such as "hostel available hai kya?" usable without requiring a translation
# service or an LLM.
HINGLISH_STOPWORDS = {
    "hai", "hain", "kya", "ki", "ka", "ke", "ko", "mein", "me", "se",
    "par", "ye", "ya", "aur", "mujhe", "mujh", "batao", "bata", "hota",
    "hoti", "hote", "milta", "milti", "wale", "wali", "wala",
    # Devanagari equivalents
    "क्या", "है", "हैं", "की", "का", "के", "को", "में", "से", "पर",
    "ये", "या", "और", "मुझे", "मुझ", "होता", "होती", "होते", "वाले",
    "वाली", "वाला",
}

# Translate only the small set of high-frequency intent/topic words needed by
# the college FAQ domain. The rest of the query remains untouched.
QUERY_ALIASES = {
    "kitni": "how much",
    "kitna": "how much",
    "kitne": "how many",
    "kaise": "how",
    "kab": "when",
    "kahan": "where",
    "kaha": "where",
    "kyon": "why",
    "kyu": "why",
    "milega": "available",
    "milenge": "available",
    "upलब्ध": "available",
    "उपलब्ध": "available",
    "कितनी": "how much",
    "कितना": "how much",
    "कितने": "how many",
    "कैसे": "how",
    "कब": "when",
    "कहाँ": "where",
    "कहा": "where",
    "क्यों": "why",
    "बताओ": "tell",
    "बता": "tell",
    "मिलता": "available",
    "मिलती": "available",
    "मिलेगा": "available",
    "फीस": "fee",
    "शुल्क": "fee",
    "खर्चा": "fee",
    "पैसा": "fee",
    "बायोटेक": "biotech",
    "बायोटेक्नोलॉजी": "biotechnology",
    "कैंटीन": "canteen",
    "खाना": "food",
    "नाश्ता": "snacks",
    "समोसा": "samosa",
    "चाय": "tea",
    "कॉफी": "coffee",
    "छात्रावास": "hostel",
    "हॉस्टल": "hostel",
    "मेस": "mess",
    "कमरा": "room",
    "वार्डन": "warden",
    "प्लेसमेंट": "placement",
    "नौकरी": "job",
    "पैकेज": "package",
    "कंपनी": "company",
    "कंपनियां": "companies",
    "प्रवेश": "admission",
    "एडमिशन": "admission",
    "दाखिला": "admission",
    "कोर्स": "course",
    "बीटेक": "btech",
    "सीएसई": "cse",
    "कंप्यूटर": "computer",
    "साइंस": "science",
    "मैकेनिकल": "mechanical",
    "सिविल": "civil",
    "इलेक्ट्रिकल": "electrical",
    "एमबीए": "mba",
    "डिप्लोमा": "diploma",
    "पॉलिटेक्निक": "polytechnic",
    "फार्मेसी": "pharmacy",
    "बीफार्म": "bpharm",
    "डीफार्म": "dpharm",
    "परीक्षा": "exam",
    "एग्जाम": "exam",
    "रिजल्ट": "result",
    "पढ़ाई": "study",
    "पास": "pass",
    "बैकलॉग": "backlog",
    "समय": "timing",
    "पुस्तकालय": "library",
    "लाइब्रेरी": "library",
    "किताब": "book",
    "किताबें": "books",
    "छात्रवृत्ति": "scholarship",
    "स्कॉलरशिप": "scholarship",
    "बस": "bus",
    "ट्रांसपोर्ट": "transport",
    "ड्रेस": "uniform",
    "यूनिफॉर्म": "uniform",
    "प्रिंसिपल": "principal",
    "डायरेक्टर": "director",
    "एचओडी": "hod",
    "डीन": "dean",
    "फैकल्टी": "faculty",
    "टीचर": "teacher",
    "प्रोफेसर": "professor",
    "स्पोर्ट्स": "sports",
    "खेल": "sports",
    "जिम": "gym",
    "फेस्ट": "fest",
    "क्लब": "club",
    "वाईफाई": "wifi",
    "इंटरनेट": "internet",
    "रैगिंग": "ragging",
    "तनाव": "stress",
}

# Domain-specific intent hints. They are used only after the normal semantic
# score is calculated, so an unrelated question is still rejected.
INTENT_HINTS = {
    "fees": {"fee", "fees", "kitni", "kitna", "कितनी", "कितना", "फीस"},
    "hostel": {"hostel", "छात्रावास"},
    "placements": {"placement", "placements", "प्लेसमेंट"},
}


def _simple_stem(word):
    """Small dependency-free English suffix stripper."""
    if len(word) <= 3:
        return word
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    if word.endswith("es") and word[-3] in ("s", "x", "z", "h"):
        return word[:-2]
    if word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    if word.endswith("ing") and len(word) > 5:
        return word[:-3]
    if word.endswith("ed") and len(word) > 4:
        return word[:-2]
    return word


def _alias_word(word):
    return QUERY_ALIASES.get(word, word)


def _tokens(text):
    """Return normalized tokens while retaining Unicode words."""
    if not text:
        return []

    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"[^0-9A-Za-z\u0900-\u097F\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    raw_tokens = text.split()
    tokens = []
    for token in raw_tokens:
        if token in STOPWORDS or token in HINGLISH_STOPWORDS:
            continue

        replacement = _alias_word(token)
        for part in replacement.split():
            if part in STOPWORDS or part in HINGLISH_STOPWORDS:
                continue
            if _NLTK_READY and LEMMATIZER is not None and part.isascii():
                try:
                    part = LEMMATIZER.lemmatize(part)
                except Exception:
                    part = _simple_stem(part)
            elif part.isascii():
                part = _simple_stem(part)

            if len(part) > 1:
                tokens.append(part)

    return tokens


def preprocess_text(text):
    """Normalize text for TF-IDF while supporting common Hinglish/Hindi terms."""
    return " ".join(_tokens(text))


def build_corpus(faqs):
    """Build normalized FAQ documents with question, keywords and category."""
    corpus = []
    for faq in faqs:
        question = faq.question if hasattr(faq, "question") else faq.get("question", "")
        keywords = faq.keywords if hasattr(faq, "keywords") else faq.get("keywords", "")
        category = faq.category if hasattr(faq, "category") else faq.get("category", "")

        # Repeating the question and category gives the actual FAQ wording and
        # category enough weight for broad queries such as "placements".
        combined = f"{question} {question} {keywords or ''} {category} {category}"
        corpus.append(preprocess_text(combined))
    return corpus


def calculate_similarity(query, corpus):
    """Return TF-IDF cosine similarity scores for every FAQ."""
    if not corpus:
        return []

    cleaned_query = preprocess_text(query)
    documents = corpus + [cleaned_query]
    vectorizer = TfidfVectorizer(ngram_range=(1, 2))

    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
    except ValueError:
        return [0.0] * len(corpus)

    query_vector = tfidf_matrix[-1]
    faq_vectors = tfidf_matrix[:-1]
    return cosine_similarity(query_vector, faq_vectors)[0].tolist()


def _token_overlap(query, faq):
    query_tokens = set(_tokens(query))
    if not query_tokens:
        return 0.0

    question = faq.question if hasattr(faq, "question") else faq.get("question", "")
    keywords = faq.keywords if hasattr(faq, "keywords") else faq.get("keywords", "")
    category = faq.category if hasattr(faq, "category") else faq.get("category", "")
    faq_tokens = set(_tokens(f"{question} {keywords or ''} {category}"))

    return len(query_tokens & faq_tokens) / len(query_tokens)


def _intent_boost(query, faq):
    """Small domain-specific boost for broad, valid college intents."""
    raw = unicodedata.normalize("NFKC", (query or "")).lower()
    q_tokens = set(_tokens(query))
    category = faq.category if hasattr(faq, "category") else faq.get("category", "")
    question = faq.question if hasattr(faq, "question") else faq.get("question", "")
    question_lower = question.lower()
    boost = 0.0

    # "college ki fees kitni hai" should prefer fee structure over fee payment.
    normalized_query = preprocess_text(query)
    if (
        category == "Fees"
        and "fee structure" in question_lower
        and (("much" in q_tokens and "fee" in q_tokens) or "fee structure" in normalized_query or "fee amount" in normalized_query)
        and "pay" not in q_tokens
    ):
        # Questions asking the amount/structure of fees should not be pulled
        # toward the separate payment-method FAQ merely because both contain
        # the word "fee".
        boost += 0.25

    # Broad hostel availability queries should prefer the availability FAQ.
    if category == "Hostel" and {"hostel", "available"}.issubset(q_tokens):
        if "accommodation available" in question_lower:
            boost += 0.12

    # Broad placement queries should use the general placement-assistance FAQ.
    if category == "Placements" and "placement" in q_tokens:
        specific_terms = {"company", "package", "training", "internship", "drive", "start"}
        if not q_tokens.intersection(specific_terms) and "placement assistance" in question_lower:
            boost += 0.12

    return boost


def find_best_match(query, faqs):
    """Return (best FAQ, hybrid confidence score)."""
    if not faqs:
        return None, 0.0

    corpus = build_corpus(faqs)
    tfidf_scores = calculate_similarity(query, corpus)
    if not tfidf_scores:
        return None, 0.0

    scores = []
    for index, faq in enumerate(faqs):
        # TF-IDF remains the primary signal. Token overlap improves short
        # natural-language queries where a key phrase is present but TF-IDF
        # alone falls just below the confidence threshold.
        overlap = _token_overlap(query, faq)
        score = (0.75 * tfidf_scores[index]) + (0.25 * overlap)
        score += _intent_boost(query, faq)
        scores.append(min(score, 1.0))

    best_index = max(range(len(scores)), key=lambda i: scores[i])
    return faqs[best_index], float(scores[best_index])
