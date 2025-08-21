from flask import render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from app.employer import employer
from app.forms import JobForm
from app.models import Job, Application
from app import db, mail
from flask_mail import Message

def employer_required(f):
    def wrapper(*args, **kwargs):
        if current_user.role.value != 'employer':
            flash('Access denied: Employers only.', 'danger')
            return redirect(url_for('main.home'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

@employer.route('/post_job', methods=['GET', 'POST'])
@login_required
@employer_required
def post_job():
    form = JobForm()
    if form.validate_on_submit():
        try:
            job = Job(title=form.title.data, description=form.description.data, employer_id=current_user.id)
            db.session.add(job)
            db.session.commit()
            flash('Job posted successfully!', 'success')
            return redirect(url_for('employer.post_job'))
        except Exception as e:
            db.session.rollback()
            flash('Error posting job. Please try again.', 'danger')
    return render_template('employer_post_job.html', form=form)

@employer.route('/view_applications')
@login_required
@employer_required
def view_applications():
    try:
        jobs = Job.query.filter_by(employer_id=current_user.id).all()
        applications = [app for job in jobs for app in job.applications]
        return render_template('employer_view_applications.html', applications=applications)
    except Exception as e:
        flash('Error loading applications. Please try again.', 'danger')
        return redirect(url_for('main.home'))