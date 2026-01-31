from flask import Blueprint

events_bp = Blueprint('events', __name__, template_folder='../../templates/events')

from . import routes  # noqa: E402,F401
