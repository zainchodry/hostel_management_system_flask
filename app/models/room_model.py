from datetime import datetime
from app.extensions import db


class Room(db.Model):
    __tablename__ = "rooms"

    id = db.Column(db.Integer, primary_key=True)
    hostel_id = db.Column(db.Integer, db.ForeignKey("hostels.id"))

    room_number = db.Column(db.String(50))
    capacity = db.Column(db.Integer)
    available_beds = db.Column(db.Integer)
    price_per_month = db.Column(db.Float)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    bookings = db.relationship("Booking", backref="room", lazy=True)

    def __repr__(self):
        return self.room_number