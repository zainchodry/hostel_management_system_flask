from flask_wtf import FlaskForm
from wtforms import (
    FloatField,
    StringField,
    SubmitField,
    SelectField,
)
from wtforms.validators import DataRequired, NumberRange


class PaymentForm(FlaskForm):
    booking_id = SelectField(
        "Booking",
        coerce=int,
        validators=[DataRequired()],
    )

    amount = FloatField(
        "Amount",
        validators=[DataRequired(), NumberRange(min=1)],
    )

    payment_method = SelectField(
        "Payment Method",
        choices=[
            ("CASH", "Cash"),
            ("BANK", "Bank Transfer"),
            ("CARD", "Card"),
            ("ONLINE", "Online"),
        ],
        validators=[DataRequired()],
    )

    transaction_id = StringField("Transaction ID")

    submit = SubmitField("Make Payment")