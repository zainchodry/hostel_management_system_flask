from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    IntegerField,
    FloatField,
    SubmitField,
    SelectField,
)
from wtforms.validators import DataRequired, NumberRange


class RoomForm(FlaskForm):
    hostel_id = SelectField(
        "Hostel",
        coerce=int,
        validators=[DataRequired()],
    )

    room_number = StringField(
        "Room Number",
        validators=[DataRequired()],
    )

    capacity = IntegerField(
        "Capacity",
        validators=[NumberRange(min=1)],
    )

    available_beds = IntegerField(
        "Available Beds",
        validators=[NumberRange(min=0)],
    )

    price_per_month = FloatField(
        "Monthly Price",
        validators=[NumberRange(min=0)],
    )

    submit = SubmitField("Save Room")