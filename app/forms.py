from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import ValidationError, DataRequired, Email, EqualTo, Length
from app.models import User


#Login Form
class LoginForm(FlaskForm):
    # Username field that must be filled in
    username = StringField('Username', validators=[DataRequired()])  # Ensures the username field is not left empty
    
    # Password field that must be filled in and must be at least 6 characters long
    password = PasswordField('Password', validators=[
        DataRequired(), 
        Length(min=6, message='Try Again, password is not long enough')
    ])
    
    # Optional checkbox to allow users to stay signed in after closing the browser
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')



# Registration Form
class RegistrationForm(FlaskForm):
    # Field for the user's desired username (must be filled in)
    username = StringField('Username', validators=[DataRequired()])
    
    # Field for the user's email address (must be valid format and not empty)
    email = StringField('Email', validators=[DataRequired(), Email()])
    
    # Password field with a minimum length requirement
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=6, message='Password must be at least 6 characters long, Try Again!')
    ])
    
    # Second password field to confirm the password (must match the first)
    password2 = PasswordField('Repeat Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    submit = SubmitField('Register')
 
    # Custom validation method to check if the username already exists in the database
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Please use a different username.')

    # Custom validation method to check if the email is already in use
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Please use a different email address.')


# Edit Profile Form
class EditProfileForm(FlaskForm):
    # Allows users to update their username (must not be empty)
    username = StringField('Username', validators=[DataRequired()])
    submit = SubmitField('Submit')