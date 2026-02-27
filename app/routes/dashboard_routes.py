from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app.models.booking_model import Booking
from app.models.payment_model import Payment
from app.models.user_model import User
from app.models.hostel_model import Hostel
from app.models.room_model import Room
from .decorators import role_required
from app.extensions import db
from sqlalchemy import func

dashboard_web_bp = Blueprint(
    "dashboard_web_bp",
    __name__,
    url_prefix="/dashboard"
)


@dashboard_web_bp.route("/")
@login_required
def dashboard():
    """Route to the correct dashboard based on user role."""
    if current_user.role == "ADMIN":
        return redirect(url_for("dashboard_web_bp.admin_dashboard"))
    elif current_user.role == "STAFF":
        return redirect(url_for("dashboard_web_bp.staff_dashboard"))
    else:
        return redirect(url_for("dashboard_web_bp.student_dashboard"))


@dashboard_web_bp.route("/admin")
@login_required
@role_required("ADMIN")
def admin_dashboard():
    stats = {
        "total_students": User.query.filter_by(role="STUDENT").count(),
        "total_staff": User.query.filter_by(role="STAFF").count(),
        "total_hostels": Hostel.query.count(),
        "total_rooms": Room.query.count(),
        "total_beds": db.session.query(func.sum(Room.capacity)).scalar() or 0,
        "available_beds": db.session.query(func.sum(Room.available_beds)).scalar() or 0,
        "total_bookings": Booking.query.count(),
        "pending_bookings": Booking.query.filter_by(status="PENDING").count(),
        "approved_bookings": Booking.query.filter_by(status="APPROVED").count(),
        "total_payments": Payment.query.count(),
        "total_revenue": db.session.query(func.sum(Payment.amount)).scalar() or 0,
    }

    recent_bookings = Booking.query.order_by(Booking.created_at.desc()).limit(5).all()
    recent_payments = Payment.query.order_by(Payment.created_at.desc()).limit(5).all()
    all_users = User.query.order_by(User.created_at.desc()).limit(10).all()

    return render_template(
        "dashboard/admin_dashboard.html",
        stats=stats,
        recent_bookings=recent_bookings,
        recent_payments=recent_payments,
        all_users=all_users,
    )


@dashboard_web_bp.route("/staff")
@login_required
@role_required("STAFF", "ADMIN")
def staff_dashboard():
    stats = {
        "pending_bookings": Booking.query.filter_by(status="PENDING").count(),
        "approved_bookings": Booking.query.filter_by(status="APPROVED").count(),
        "total_rooms": Room.query.count(),
        "available_beds": db.session.query(func.sum(Room.available_beds)).scalar() or 0,
        "total_students": User.query.filter_by(role="STUDENT").count(),
        "total_payments": Payment.query.count(),
        "total_revenue": db.session.query(func.sum(Payment.amount)).scalar() or 0,
    }

    pending_bookings = Booking.query.filter_by(status="PENDING").order_by(
        Booking.created_at.desc()
    ).all()
    recent_payments = Payment.query.order_by(Payment.created_at.desc()).limit(5).all()

    return render_template(
        "dashboard/staff_dashboard.html",
        stats=stats,
        pending_bookings=pending_bookings,
        recent_payments=recent_payments,
    )


@dashboard_web_bp.route("/student")
@login_required
@role_required("STUDENT")
def student_dashboard():
    my_bookings = Booking.query.filter_by(
        student_id=current_user.id
    ).order_by(Booking.created_at.desc()).all()

    my_payments = Payment.query.filter_by(
        student_id=current_user.id
    ).order_by(Payment.created_at.desc()).all()

    active_booking = Booking.query.filter_by(
        student_id=current_user.id, status="APPROVED"
    ).first()

    room_info = None
    if active_booking:
        room_info = Room.query.get(active_booking.room_id)

    stats = {
        "total_bookings": len(my_bookings),
        "active_booking": active_booking is not None,
        "total_paid": sum(p.amount for p in my_payments),
        "room_number": room_info.room_number if room_info else "N/A",
        "hostel_name": room_info.hostel.name if room_info else "N/A",
    }

    return render_template(
        "dashboard/student_dashboard.html",
        stats=stats,
        my_bookings=my_bookings,
        my_payments=my_payments,
        active_booking=active_booking,
        room_info=room_info,
    )
