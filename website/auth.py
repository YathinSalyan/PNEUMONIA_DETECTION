from flask import Flask, Blueprint, render_template, request, redirect, url_for, flash, session
# from werkzeug.security import generate_password_hash,check_password_hash
from . import mongo
from flask_login import login_user,logout_user,login_required
from .model import User


auth = Blueprint('auth',__name__)

@auth.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        firstname = request.form.get('first_name')
        lastname = request.form.get('last_name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        password = request.form.get('password')
        password_confirm = request.form.get('confirm_password')
        
        users = mongo.db.users
        
        if users.find_one({'email': email}):
            flash('Email already exists. Please choose a different one.', 'error')
        elif len(email) < 4:
            flash("Email must be greater than 3 characters.", category='error')
        elif len(password) < 7:
            flash("Password must be at least 7 characters.", category='error')
        elif password != password_confirm:
            flash("Passwords don't match.", category='error')
        else:
            # hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
            # users.insert_one({'firstname': firstname, 'lastname': lastname, 'email': email, 'phone': phone, 'password': hashed_password})
            users.insert_one({'firstname': firstname, 'lastname': lastname, 'email': email, 'phone': phone, 'password': password})

            flash('Account created successfully!', 'success')
            return redirect(url_for('auth.login'))

    return render_template('signup.html')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        users = mongo.db.users
        user = users.find_one({'email': email})

        # if user and check_password_hash(user['password'], password):
        if user and user['password']== password:
            user_obj = User(user)
            login_user(user_obj)
            flash('Login Success.', 'success')
            return redirect(url_for('views.home'))

        flash('Invalid email or password.', 'error')

    return render_template('login.html')

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))