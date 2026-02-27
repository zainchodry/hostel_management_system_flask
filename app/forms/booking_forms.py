from flask_wtf import FlaskForm
from wtforms import DateField, SubmitField, SelectField
from wtforms.validators import DataRequired, ValidationError
from datetime import date


class BookingForm(FlaskForm):
    room_id = SelectField(
        "Room",
        coerce=int,
        validators=[DataRequired()],
    )

    start_date = DateField(
        "Start Date",
        validators=[DataRequired()],
    )

    end_date = DateField(
        "End Date",
        validators=[DataRequired()],
    )

    submit = SubmitField("Book Room")

    def validate_start_date(self, field):
        if field.data < date.today():
            raise ValidationError("Start date cannot be in the past.")

    def validate_end_date(self, field):
        if self.start_date.data and field.data:
            if field.data <= self.start_date.data:
                raise ValidationError(
                    "End date must be after start date."
                )