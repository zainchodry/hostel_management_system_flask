from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.models.user_model import User
from app.models.payment_model import Payment
from .decorators import role_required
from app.extensions import db

payment_web_bp = Blueprint(
    "payment_web_bp",
    __name__,
    url_prefix="/payments"
)

@payment_web_bp.route("/pay", methods=["GET"])
@login_required
@role_required("ADMIN", "STAFF")
def pay_fee_page():
    students = User.query.filter_by(role="STUDENT").all()
    return render_template("payments/pay_fee.html", students=students)

@payment_web_bp.route("/pay", methods=["POST"])
@login_required
@role_required("ADMIN", "STAFF")
def process_payment():
    student_id = request.form.get("student_id")
    amount = float(request.form.get("amount"))
    method = request.form.get("payment_method")

    if amount <= 0:
        flash("Invalid amount", "danger")
        return redirect(url_for("payment_web_bp.pay_fee_page"))

    fee = Payment(
        student_id=student_id,
        amount=amount,
        status="PAID",
        payment_method=method
    )

    db.session.add(fee)
    db.session.commit()

    flash("Payment successful", "success")
    return redirect(url_for("payment_web_bp.pay_fee_page"))

