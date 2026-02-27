from datetime import datetime
from app.extensions import db


class Hostel(db.Model):
    __tablename__ = "hostels"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    address = db.Column(db.Text)
    total_rooms = db.Column(db.Integer)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    rooms = db.relationship("Room", backref="hostel", lazy=True)

    def __repr__(self):
        return self.name