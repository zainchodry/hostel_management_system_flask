from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    SelectField,
)
from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo,
    ValidationError,
)

from app.models.user_model import User


class RegisterForm(FlaskForm):
    name = StringField(
        "Full Name",
        validators=[DataRequired(), Length(min=2, max=150)],
    )

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()],
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=6)],
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match"),
        ],
    )

    role = SelectField(
        "Role",
        choices=[
            ("STUDENT", "Student"),
            ("STAFF", "Staff"),
            ("ADMIN", "Admin"),
        ],
        default="STUDENT",
    )

    submit = SubmitField("Register")

    def validate_email(self, field):
        user = User.query.filter_by(email=field.data).first()
        if user:
            raise ValidationError("Email already registered.")


class LoginForm(FlaskForm):
    email = StringField(
        "Email",
        validators=[DataRequired(), Email()],
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()],
    )

    submit = SubmitField("Login")

class ForgotPasswordForm(FlaskForm):
    email = StringField(
        "Email",
        validators=[DataRequired(), Email()],
    )

    submit = SubmitField("Send OTP")

    def validate_email(self, field):
        user = User.query.filter_by(email=field.data).first()
        if not user:
            raise ValidationError("No account found with this email.")

class ResetPasswordForm(FlaskForm):
    email = StringField(
        "Email",
        validators=[DataRequired(), Email()],
    )

    otp = StringField(
        "OTP Code",
        validators=[DataRequired(), Length(min=4, max=10)],
    )

    new_password = PasswordField(
        "New Password",
        validators=[DataRequired(), Length(min=6)],
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("new_password", message="Passwords must match"),
        ],
    )

    submit = SubmitField("Reset Password")


class ChangePasswordForm(FlaskForm):
    old_password = PasswordField(
        "Old Password",
        validators=[DataRequired()],
    )

    new_password = PasswordField(
        "New Password",
        validators=[DataRequired(), Length(min=6)],
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("new_password", message="Passwords must match"),
        ],
    )

    submit = SubmitField("Change Password")