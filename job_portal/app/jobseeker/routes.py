from flask import render_template, flash, redirect, url_for, request
from flask_login import login_required, current_user
from app.jobseeker import jobseeker
from app.forms import ProfileForm
from app.models import Job, Application
from app import db, mail
from flask_mail import Message

def jobseeker_required(f):
    def wrapper(*args, **kwargs):
        if current_user.role.value != 'jobseeker':
            flash('Access denied: Jobseekers only.', 'danger')
            return redirect(url_for('main.home'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

@jobseeker.route('/profile', methods=['GET', 'POST'])
@login_required
@jobseeker_required
def profile():
    form = ProfileForm(obj=current_user)
    if form.validate_on_submit():
        try:
            current_user.full_name = form.full_name.data
            current_user.resume = form.resume.data
            db.session.commit()
            flash('Profile updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error updating profile. Please try again.', 'danger')
    return render_template('jobseeker_profile.html', form=form)

@jobseeker.route('/browse_jobs')
@login_required
@jobseeker_required
def browse_jobs():
    try:
        jobs = Job.query.all()
        return render_template('jobseeker_browse_jobs.html', jobs=jobs)
    except Exception as e:
        flash('Error loading jobs. Please try again.', 'danger')
        return redirect(url_for('main.home'))

@jobseeker.route('/apply/<int:job_id>', methods=['POST'])
@login_required
@jobseeker_required
def apply(job_id):
    try:
        job = Job.query.get_or_404(job_id)
        if Application.query.filter_by(job_id=job_id, jobseeker_id=current_user.id).first():
            flash('You have already applied for this job.', 'warning')
            return redirect(url_for('jobseeker.browse_jobs'))
        application = Application(job_id=job_id, jobseeker_id=current_user.id)
        db.session.add(application)
        db.session.commit()
        # Send email notification to employer
        employer = job.employer
        msg = Message('New Job Application', recipients=[employer.email])
        msg.body = f'Jobseeker {current_user.username} has applied for your job: {job.title}'
        mail.send(msg)
        flash('Application submitted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error applying for job. Please try again.', 'danger')
    return redirect(url_for('jobseeker.browse_jobs'))

@jobseeker.route('/applied_jobs')
@login_required
@jobseeker_required
def applied_jobs():
    try:
        applications = Application.query.filter_by(jobseeker_id=current_user.id).all()
        return render_template('jobseeker_applied_jobs.html', applications=applications)
    except Exception as e:
        flash('Error loading applied jobs. Please try again.', 'danger')
        return redirect(url_for('main.home'))