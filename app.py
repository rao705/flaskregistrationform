import os
from flask import Flask, render_template, redirect, url_for, flash
from forms import RegisterForm
from models import db, User
from werkzeug.security import generate_password_hash

app = Flask(__name__)

# Secret key from environment variable
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'devkey')

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        try:
            # Check if email already exists
            existing_user = User.query.filter_by(email=form.email.data).first()
            if existing_user:
                flash("Email already registered!", "danger")
                return redirect(url_for('register'))

            # Hash the password before storing
            hashed_password = generate_password_hash(form.password.data)

            # Create new user object
            new_user = User(
                username=form.username.data,
                email=form.email.data,
                password=hashed_password
            )

            db.session.add(new_user)
            db.session.commit()

            flash("Registration done!", "success")
            return redirect(url_for('register'))

        except Exception as e:
            db.session.rollback()
            flash("Something went wrong while saving data", "danger")
            print("Error:", e)

    return render_template('register.html', form=form)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)