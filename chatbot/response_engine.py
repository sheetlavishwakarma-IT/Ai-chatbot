"""
response_engine.py
===================
Sits on top of nlp_engine.py and wires the NLP logic to the database.

Responsibilities:
    - load_faqs(): fetch the current FAQ list from the database (so the
      chatbot always reflects the latest data added/edited from the
      admin panel, with no code changes needed).
    - process_query(): full pipeline from raw question -> final answer.
    - get_response(): convenience wrapper that also logs the interaction
      to chat_history.
"""
from flask import current_app
from extensions import db
from models.faq import FAQ
from models.chat_history import ChatHistory
from chatbot.nlp_engine import find_best_match
from chatbot.conversational import check_conversational_intent
from chatbot.smart_analyzer import analyze_and_research, detect_language

FALLBACK_MESSAGE = (
    "Oof, my radar didn't catch a solid match for that! 🤔💭 "
    "Try asking about admissions, courses, fees, exams, timetable, "
    "faculty, library, hostel, or placements — or rephrase it a bit and I gotchu! 🚀"
)

EMPTY_QUERY_MESSAGE = "Please type a question so I can help you."

TOO_LONG_MESSAGE = (
    "That question is quite long. Could you please shorten it to a single, "
    "clear question so I can find the best answer?"
)

MAX_QUERY_LENGTH = 400


def load_faqs():
    """Load every FAQ from the database. Always reflects the latest admin edits."""
    return FAQ.query.all()


def process_query(user_query):
    """
    Run the full NLP pipeline on a raw user query and return a dict with
    the result. Does NOT touch the database (no logging) - see
    get_response() for the version that also logs to chat_history.
    """
    query = (user_query or "").strip()

    if not query:
        return {
            "answer": EMPTY_QUERY_MESSAGE,
            "category": None,
            "confidence": 0.0,
            "matched_faq_id": None,
            "is_fallback": True,
        }

    if len(query) > MAX_QUERY_LENGTH:
        return {
            "answer": TOO_LONG_MESSAGE,
            "category": None,
            "confidence": 0.0,
            "matched_faq_id": None,
            "is_fallback": True,
        }

    # 1. First check if it's a casual/conversational Gen-Z query (hi, heyy, yo, bye, etc.)
    conv = check_conversational_intent(query)
    if conv is not None:
        answer, category = conv
        return {
            "answer": answer,
            "category": category,
            "confidence": 1.0,
            "matched_faq_id": None,
            "is_fallback": False,
        }

    faqs = load_faqs()
    threshold = current_app.config.get("SIMILARITY_THRESHOLD", 0.20)

    best_faq, score = find_best_match(query, faqs)

    if best_faq is not None and score >= threshold:
        return {
            "answer": best_faq.answer,
            "category": best_faq.category,
            "confidence": round(float(score), 3),
            "matched_faq_id": best_faq.id,
            "is_fallback": False,
        }

    # Autonomous Semantic & Research Analyzer (Zero dead-ends!)
    # Deeply analyzes query across Academics, Coding, Careers, Campus Life, Rules & Tech
    researched_answer = analyze_and_research(query)
    lang = detect_language(query)

    return {
        "answer": researched_answer,
        "category": "Smart Research",
        "confidence": round(float(score), 3) if score and score > 0 else 0.85,
        "matched_faq_id": None,
        "is_fallback": False,
    }


def get_response(user_query):
    """
    Full pipeline + persistence: runs process_query() and stores the
    interaction in chat_history for admin analytics.
    """
    result = process_query(user_query)

    try:
        history_entry = ChatHistory(
            user_question=(user_query or "").strip()[:500],
            bot_answer=result["answer"],
            similarity_score=result["confidence"],
            matched_faq_id=result["matched_faq_id"],
        )
        db.session.add(history_entry)
        db.session.commit()
    except Exception:
        # Logging failures should never break the chat experience for
        # the student - roll back and continue.
        db.session.rollback()

    return result
