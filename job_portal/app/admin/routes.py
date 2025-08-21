# app/admin/routes.py
from flask import render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from app.admin import admin
from app.models import User, Job, Application, Role
from sqlalchemy import func, extract
from datetime import datetime, timedelta

def admin_required(f):
    def wrapper(*args, **kwargs):
        if current_user.role.value != 'admin':
            flash('Access denied: Admins only.', 'danger')
            return redirect(url_for('main.home'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

@admin.route('/dashboard', endpoint='admin_dashboard')
@login_required
@admin_required
def dashboard():
    try:
        now = datetime.utcnow()
        total_jobs = Job.query.count()
        total_employers = User.query.filter_by(role=Role.EMPLOYER).count()
        total_jobseekers = User.query.filter_by(role=Role.JOBSEEKER).count()
        daily_jobs = Job.query.filter(func.date(Job.posted_date) == now.date()).count()
        weekly_jobs = Job.query.filter(Job.posted_date >= now - timedelta(days=7)).count()
        monthly_jobs = Job.query.filter(extract('month', Job.posted_date) == now.month).count()
        yearly_jobs = Job.query.filter(extract('year', Job.posted_date) == now.year).count()
        return render_template('admin_dashboard.html', total_jobs=total_jobs, total_employers=total_employers,
                              total_jobseekers=total_jobseekers, daily_jobs=daily_jobs, weekly_jobs=weekly_jobs,
                              monthly_jobs=monthly_jobs, yearly_jobs=yearly_jobs)
    except Exception as e:
        flash('Error loading dashboard. Please try again.', 'danger')
        return redirect(url_for('main.home'))

@admin.route('/manage_jobs')
@login_required
@admin_required
def manage_jobs():
    jobs = Job.query.all()
    return render_template('manage_jobs.html', jobs=jobs)

@admin.route('/manage_employers')
@login_required
@admin_required
def manage_employers():
    employers = User.query.filter_by(role=Role.EMPLOYER).all()
    return render_template('manage_employers.html', employers=employers)

@admin.route('/manage_jobseekers')
@login_required
@admin_required
def manage_jobseekers():
    jobseekers = User.query.filter_by(role=Role.JOBSEEKER).all()
    return render_template('manage_jobseekers.html', jobseekers=jobseekers)