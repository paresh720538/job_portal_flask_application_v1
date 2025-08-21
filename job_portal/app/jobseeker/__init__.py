from flask import Blueprint
jobseeker = Blueprint('jobseeker', __name__)
from . import routes