from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models.booking_model import Booking
from app.models.user_model import User
from app.models.room_model import Room
from app.forms.booking_forms import BookingForm
from .decorators import role_required
from app.extensions import db

booking_web_bp = Blueprint(
    "booking_web_bp",
    __name__,
    url_prefix="/booking"
)


@booking_web_bp.route("/room", methods=["GET", "POST"])
@login_required
@role_required("ADMIN", "STAFF")
def room_booking_page():
    form = BookingForm()
    form.room_id.choices = [
        (r.id, f"{r.room_number} ({r.hostel.name}) — {r.available_beds} beds free")
        for r in Room.query.filter(Room.available_beds > 0).all()
    ]

    students = User.query.filter_by(role="STUDENT").all()
    bookings = Booking.query.order_by(Booking.created_at.desc()).all()

    if form.validate_on_submit():
        student_id = request.form.get("student_id")
        room = Room.query.get(form.room_id.data)

        if not room or room.available_beds <= 0:
            flash("Room is full", "danger")
            return redirect(url_for("booking_web_bp.room_booking_page"))

        # Prevent double booking
        existing = Booking.query.filter_by(
            student_id=student_id, status="APPROVED"
        ).first()
        if existing:
            flash("Student already has an active booking", "warning")
            return redirect(url_for("booking_web_bp.room_booking_page"))

        booking = Booking(
            student_id=student_id,
            room_id=form.room_id.data,
            start_date=form.start_date.data,
            end_date=form.end_date.data,
            status="PENDING",
        )

        db.session.add(booking)
        db.session.commit()

        flash("Booking created successfully", "success")
        return redirect(url_for("booking_web_bp.room_booking_page"))

    return render_template(
        "booking/room_booking.html",
        form=form,
        students=students,
        bookings=bookings,
    )


@booking_web_bp.route("/<int:booking_id>/approve", methods=["POST"])
@login_required
@role_required("ADMIN", "STAFF")
def approve_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    room = Room.query.get(booking.room_id)

    if room.available_beds <= 0:
        flash("No beds available in this room", "danger")
        return redirect(url_for("booking_web_bp.room_booking_page"))

    booking.status = "APPROVED"
    room.available_beds -= 1
    db.session.commit()

    flash("Booking approved", "success")
    return redirect(url_for("booking_web_bp.room_booking_page"))


@booking_web_bp.route("/<int:booking_id>/reject", methods=["POST"])
@login_required
@role_required("ADMIN", "STAFF")
def reject_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    booking.status = "REJECTED"
    db.session.commit()

    flash("Booking rejected", "info")
    return redirect(url_for("booking_web_bp.room_booking_page"))
