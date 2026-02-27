from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.extensions import db
from app.models.hostel_model import Hostel
from app.forms.hostel_forms import HostelForm
from .decorators import role_required

hostel_bp = Blueprint("hostel", __name__, url_prefix="/hostels")

@hostel_bp.route("/")
@login_required
def list_hostels():
    hostels = Hostel.query.order_by(Hostel.id.desc()).all()
    return render_template("hostels/list.html", hostels=hostels)

@hostel_bp.route("/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN", "STAFF")
def create_hostel():
    form = HostelForm()

    if form.validate_on_submit():
        hostel = Hostel(
            name=form.name.data.strip(),
            address=form.address.data,
            total_rooms=form.total_rooms.data or 0,
        )
        db.session.add(hostel)
        db.session.commit()

        flash("Hostel created successfully", "success")
        return redirect(url_for("hostel.list_hostels"))

    return render_template("hostels/create.html", form=form)

@hostel_bp.route("/<int:hostel_id>/edit", methods=["GET", "POST"])
@login_required
@role_required("ADMIN", "STAFF")
def edit_hostel(hostel_id):
    hostel = Hostel.query.get_or_404(hostel_id)
    form = HostelForm(obj=hostel)

    if form.validate_on_submit():
        hostel.name = form.name.data
        hostel.address = form.address.data
        hostel.total_rooms = form.total_rooms.data or 0

        db.session.commit()

        flash("Hostel updated", "success")
        return redirect(url_for("hostel.list_hostels"))

    return render_template("hostels/edit.html", form=form, hostel=hostel)

@hostel_bp.route("/<int:hostel_id>/delete", methods=["POST"])
@login_required
@role_required("ADMIN")
def delete_hostel(hostel_id):
    hostel = Hostel.query.get_or_404(hostel_id)

    db.session.delete(hostel)
    db.session.commit()

    flash("Hostel deleted", "success")
    return redirect(url_for("hostel.list_hostels"))
