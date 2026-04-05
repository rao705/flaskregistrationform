from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class RegisterForm(FlaskForm):

    # Username must not be empty
    username = StringField(
        'Username',
        validators=[DataRequired(), Length(min=3, max=20)]
    )

    # Email must be valid
    email = StringField(
        'Email',
        validators=[DataRequired(), Email()]
    )

    # Password minimum length 6
    password = PasswordField(
        'Password',
        validators=[DataRequired(), Length(min=6)]
    )

    submit = SubmitField('Register')