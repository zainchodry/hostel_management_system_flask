import random
import time

from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from flask_login import login_user, logout_user, login_required, current_user
from flask_mail import Message

from app.extensions import db, mail
from werkzeug.security import generate_password_hash, check_password_hash
from app.models.user_model import User
from app.forms.auth_forms import (
    RegisterForm,
    LoginForm,
    ForgotPasswordForm,
    ResetPasswordForm,
    ChangePasswordForm,
)

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

OTP_STORAGE = {}
OTP_EXPIRY_SECONDS = 300


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard_web_bp.dashboard"))
    form = RegisterForm()

    if form.validate_on_submit():
        hashed_pw = generate_password_hash(form.password.data)

        user = User(
            name=form.name.data.strip(),
            email=form.email.data.lower().strip(),
            password=hashed_pw,
            role=form.role.data,
            is_active=True,
        )

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please login.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard_web_bp.dashboard"))
    form = LoginForm()

    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        user = User.query.filter_by(email=email).first()

        if not user:
            flash("Invalid credentials", "danger")
            return render_template("auth/login.html", form=form)

        if not user.is_active:
            flash("Account is inactive", "danger")
            return render_template("auth/login.html", form=form)

        if check_password_hash(user.password, form.password.data):
            login_user(user, remember=True)
            flash("Login successful", "success")
            return redirect(url_for("dashboard_web_bp.dashboard"))
        else:
            flash("Invalid credentials", "danger")

    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully", "success")
    return redirect(url_for("auth.login"))


@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    form = ForgotPasswordForm()

    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        otp = str(random.randint(100000, 999999))

        OTP_STORAGE[email] = {
            "otp": otp,
            "time": time.time(),
        }

        try:
            msg = Message(
                subject="Password Reset OTP",
                recipients=[email],
                body=f"Your OTP is {otp}. It expires in 5 minutes.",
            )
            mail.send(msg)
            flash("OTP sent to your email", "info")
        except Exception:
            flash(f"Could not send email. Your OTP is: {otp}", "warning")

        return redirect(url_for("auth.reset_password"))

    return render_template("auth/forgot_password.html", form=form)


@auth_bp.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    form = ResetPasswordForm()

    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        otp = form.otp.data.strip()
        new_password = form.new_password.data

        stored = OTP_STORAGE.get(email)

        if not stored:
            flash("OTP not found. Request again.", "danger")
            return redirect(url_for("auth.forgot_password"))

        if time.time() - stored["time"] > OTP_EXPIRY_SECONDS:
            OTP_STORAGE.pop(email, None)
            flash("OTP expired", "danger")
            return redirect(url_for("auth.forgot_password"))

        if stored["otp"] != otp:
            flash("Invalid OTP", "danger")
            return redirect(url_for("auth.reset_password"))

        user = User.query.filter_by(email=email).first_or_404()
        user.password = generate_password_hash(new_password)

        db.session.commit()
        OTP_STORAGE.pop(email, None)

        flash("Password reset successful", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/reset_password.html", form=form)


@auth_bp.route("/change-password", methods=["GET", "POST"])
@login_required
def change_password():
    form = ChangePasswordForm()

    if form.validate_on_submit():
        if not check_password_hash(current_user.password, form.old_password.data):
            flash("Old password incorrect", "danger")
            return redirect(url_for("auth.change_password"))

        current_user.password = generate_password_hash(form.new_password.data)

        db.session.commit()

        flash("Password changed successfully", "success")
        return redirect(url_for("dashboard_web_bp.dashboard"))

    return render_template("auth/change_password.html", form=form)