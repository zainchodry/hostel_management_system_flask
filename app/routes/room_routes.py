from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from app.extensions import db
from app.models.room_model import Room
from app.models.hostel_model import Hostel
from app.forms.room_forms import RoomForm
from .decorators import role_required

room_bp = Blueprint("room", __name__, url_prefix="/rooms")

@room_bp.route("/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN", "STAFF")
def create_room():
    form = RoomForm()
    form.hostel_id.choices = [(h.id, h.name) for h in Hostel.query.all()]

    if form.validate_on_submit():
        if form.available_beds.data > form.capacity.data:
            flash("Available beds cannot exceed capacity", "danger")
            return render_template("rooms/create.html", form=form)

        room = Room(
            hostel_id=form.hostel_id.data,
            room_number=form.room_number.data,
            capacity=form.capacity.data,
            available_beds=form.available_beds.data,
            price_per_month=form.price_per_month.data,
        )

        db.session.add(room)
        db.session.commit()

        flash("Room created successfully", "success")
        return redirect(url_for("hostel.list_hostels"))

    return render_template("rooms/create.html", form=form)
