
## Description
This project is a simple user registration system built using Flask. 
It allows users to register with a username, email, and password. 
Passwords are securely stored using hashing.

## Features
- User registration form
- Input validation using Flask-WTF
- Password hashing for security
- SQLite database storage

## Installation

1. Install dependencies:
pip install -r requirements.txt

2. Run the application:
python app.py

3. Open browser:
http://127.0.0.1:5000/

## Notes
- Passwords are hashed using Werkzeug for security.
- Error handling is implemented for database operations.