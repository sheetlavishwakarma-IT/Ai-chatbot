"""
routes/admin.py
================
Admin authentication (email OTP, password creation, login/logout) plus
the server-rendered admin pages (login screen, dashboard, FAQ manager, notice manager).
"""
import random
import re
from datetime import datetime, timedelta
from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for
from extensions import db
from models.admin import Admin, EmailOTP
from routes import generate_csrf_token, login_required
from services.email_service import send_otp_email

admin_bp = Blueprint("admin", __name__)


# ---------------------------------------------------------------------------
# Email OTP & Password Creation Endpoints
# ---------------------------------------------------------------------------

EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"


@admin_bp.route("/api/admin/send-otp", methods=["POST"])
def api_send_otp():
    """Generates a 6-digit OTP and dispatches it to the admin's email."""
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()

    if not email or not re.match(EMAIL_REGEX, email):
        return jsonify({"success": False, "error": "Please enter a valid email address."}), 400

    # Invalidate any previously unverified OTPs for this email
    EmailOTP.query.filter_by(email=email, verified=False).delete()

    # Generate 6-digit numeric OTP
    otp_code = f"{random.randint(100000, 999999)}"
    expires_at = datetime.utcnow() + timedelta(minutes=10)

    otp_record = EmailOTP(
        email=email,
        otp_code=otp_code,
        expires_at=expires_at,
        verified=False
    )
    db.session.add(otp_record)
    db.session.commit()

    # Send the email using the email service
    res = send_otp_email(email, otp_code)

    return jsonify({
        "success": True,
        "message": res.get("message", "OTP sent to your email address."),
        "dev_otp": res.get("dev_otp"),
        "sent_real_email": res.get("sent_real_email", False)
    }), 200


@admin_bp.route("/api/admin/verify-otp", methods=["POST"])
def api_verify_otp():
    """Verifies the 6-digit OTP sent to the admin's email."""
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    otp = (data.get("otp") or "").strip()

    if not email or not otp:
        return jsonify({"success": False, "error": "Email and OTP code are required."}), 400

    otp_record = (
        EmailOTP.query.filter_by(email=email, verified=False)
        .order_by(EmailOTP.created_at.desc())
        .first()
    )

    if not otp_record or not otp_record.is_valid(otp):
        return jsonify({"success": False, "error": "Invalid or expired OTP. Please request a new one."}), 400

    # Mark as verified
    otp_record.verified = True
    db.session.commit()

    # Store verification in session so password creation can proceed
    session["otp_verified_email"] = email

    return jsonify({
        "success": True,
        "message": "OTP verified successfully! Please create your password."
    }), 200


@admin_bp.route("/api/admin/create-password", methods=["POST"])
def api_create_password():
    """Creates/resets the admin password after successful OTP verification."""
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    confirm_password = data.get("confirm_password") or ""

    verified_email = session.get("otp_verified_email")
    if not verified_email or verified_email != email:
        return jsonify({
            "success": False,
            "error": "Session verification expired or invalid. Please verify your OTP again."
        }), 403

    if len(password) < 6:
        return jsonify({"success": False, "error": "Password must be at least 6 characters long."}), 400

    if password != confirm_password:
        return jsonify({"success": False, "error": "Passwords do not match."}), 400

    # Find existing admin by email or username
    admin = Admin.query.filter((Admin.email == email) | (Admin.username == email)).first()

    if not admin:
        # Base username on email prefix
        base_username = email.split("@")[0]
        # Ensure unique username
        existing = Admin.query.filter_by(username=base_username).first()
        if existing and existing.email != email:
            base_username = f"{base_username}_{random.randint(100, 999)}"

        admin = Admin(username=base_username, email=email)
        admin.set_password(password)
        db.session.add(admin)
    else:
        admin.email = email
        admin.set_password(password)

    db.session.commit()

    # Clear OTP verification from session and log in the admin
    session.clear()
    session.permanent = True
    session["admin_id"] = admin.id
    session["admin_username"] = admin.username
    csrf_token = generate_csrf_token()
    session["csrf_token"] = csrf_token

    return jsonify({
        "success": True,
        "message": "Password created successfully! Logging you in...",
        "redirect": url_for("admin.admin_dashboard_page"),
        "data": {"username": admin.username, "csrf_token": csrf_token}
    }), 200


# ---------------------------------------------------------------------------
# Direct Login & Logout
# ---------------------------------------------------------------------------

@admin_bp.route("/api/admin/login", methods=["POST"])
def api_login():
    """Direct login with Username/Email and Password."""
    data = request.get_json(silent=True) or {}
    login_id = (data.get("username") or data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not login_id or not password:
        return jsonify({"success": False, "error": "Username/Email and password are required."}), 400

    admin = Admin.query.filter(
        (Admin.username == login_id) | (Admin.email == login_id)
    ).first()

    if not admin or not admin.check_password(password):
        return jsonify({"success": False, "error": "Invalid login credentials."}), 401

    session.clear()
    session.permanent = True
    session["admin_id"] = admin.id
    session["admin_username"] = admin.username
    csrf_token = generate_csrf_token()
    session["csrf_token"] = csrf_token

    return jsonify({
        "success": True,
        "data": {"username": admin.username, "csrf_token": csrf_token},
    }), 200


@admin_bp.route("/api/admin/logout", methods=["POST"])
@login_required
def api_logout():
    session.clear()
    return jsonify({"success": True, "message": "Logged out successfully."}), 200


# ---------------------------------------------------------------------------
# Server-rendered admin pages
# ---------------------------------------------------------------------------

@admin_bp.route("/admin")
@admin_bp.route("/admin/login")
def admin_login_page():
    if session.get("admin_id"):
        return redirect(url_for("admin.admin_dashboard_page"))
    return render_template("admin/login.html")


@admin_bp.route("/admin/dashboard")
def admin_dashboard_page():
    if not session.get("admin_id"):
        return redirect(url_for("admin.admin_login_page"))
    return render_template(
        "admin/dashboard.html",
        username=session.get("admin_username"),
        csrf_token=session.get("csrf_token", ""),
    )


@admin_bp.route("/admin/faqs")
def admin_faqs_page():
    if not session.get("admin_id"):
        return redirect(url_for("admin.admin_login_page"))
    return render_template(
        "admin/faqs.html",
        username=session.get("admin_username"),
        csrf_token=session.get("csrf_token", ""),
    )


@admin_bp.route("/admin/notices")
def admin_notices_page():
    if not session.get("admin_id"):
        return redirect(url_for("admin.admin_login_page"))
    return render_template(
        "admin/notices.html",
        username=session.get("admin_username"),
        csrf_token=session.get("csrf_token", ""),
    )
