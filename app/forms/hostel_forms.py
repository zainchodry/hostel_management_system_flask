from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange


class HostelForm(FlaskForm):
    name = StringField(
        "Hostel Name",
        validators=[DataRequired(), Length(min=2, max=150)],
    )

    address = StringField(
        "Address",
        validators=[Length(max=500)],
    )

    total_rooms = IntegerField(
        "Total Rooms",
        validators=[NumberRange(min=1)],
    )

    submit = SubmitField("Save Hostel")