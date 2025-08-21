from flask import render_template, send_from_directory
from app.main import main
import os

@main.route('/')
@main.route('/home')
def home():
    return render_template('home.html', static_files=os.listdir('app/static'))

@main.route('/favicon.ico')
def favicon():
    return send_from_directory('static', 'favicon.ico')