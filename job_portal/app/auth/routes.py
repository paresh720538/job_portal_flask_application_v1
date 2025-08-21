from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from werkzeug.urls import url_parse
from app import db, mail
from app.auth import auth
from app.forms import LoginForm, RegistrationForm
from app.models import User, Role
from flask_mail import Message

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    form = LoginForm()
    if form.validate_on_submit():
        try:
            user = User.query.filter_by(username=form.username.data).first()
            if user is None or not user.check_password(form.password.data):
                flash('Invalid username or password', 'danger')
                return redirect(url_for('auth.login'))
            login_user(user)
            next_page = request.args.get('next')
            if not next_page or url_parse(next_page).netloc != '':
                next_page = url_for('main.home')
            return redirect(next_page)
        except Exception as e:
            flash('An error occurred during login. Please try again.', 'danger')
            return redirect(url_for('auth.login'))
    return render_template('login.html', form=form)


@auth.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    form = RegistrationForm()
    
    if form.validate_on_submit():
        try:
            # Check if username already exists
            existing_user = User.query.filter_by(username=form.username.data).first()
            if existing_user:
                form.username.errors.append('Username already exists. Please choose a different one.')
                return render_template('register.html', form=form)
            
            # Check if email already exists
            existing_email = User.query.filter_by(email=form.email.data).first()
            if existing_email:
                form.email.errors.append('Email already registered. Please use a different email.')
                return render_template('register.html', form=form)
            
            # Create new user
            user = User(username=form.username.data, email=form.email.data, role=Role(form.role.data))
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            
            # Send confirmation email
            try:
                msg = Message('Welcome to Job Portal', recipients=[user.email])
                msg.body = f'Hello {user.username},\nYour registration is successful!'
                mail.send(msg)
                flash('Registration successful! Check your email for confirmation.', 'success')
            except Exception as email_error:
                # User is created but email failed - still consider registration successful
                flash('Registration successful! However, confirmation email could not be sent.', 'warning')
                print(f"Email sending failed: {email_error}")
            
            return redirect(url_for('auth.login'))
            
        except IntegrityError as e:
            db.session.rollback()
            # Handle database constraint violations
            error_msg = str(e.orig).lower()
            if 'username' in error_msg:
                form.username.errors.append('Username already exists. Please choose a different one.')
            elif 'email' in error_msg:
                form.email.errors.append('Email already registered. Please use a different email.')
            else:
                flash('Registration failed due to database constraint. Please check your input.', 'danger')
            return render_template('register.html', form=form)
            
        except ValueError as e:
            db.session.rollback()
            # Handle role conversion or other value errors
            if 'role' in str(e).lower():
                form.role.errors.append('Invalid role selected. Please choose a valid role.')
            else:
                flash(f'Invalid input: {str(e)}', 'danger')
            return render_template('register.html', form=form)
            
        except Exception as e:
            db.session.rollback()
            # Handle any other unexpected errors
            flash('Registration failed due to an unexpected error. Please try again.', 'danger')
            print(f"Registration error: {e}")  # Log the actual error for debugging
            return render_template('register.html', form=form)
    
    # If form validation fails, return the form with errors
    return render_template('register.html', form=form)

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.home'))