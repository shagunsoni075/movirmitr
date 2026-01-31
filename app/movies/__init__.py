from flask import Blueprint

movies_bp = Blueprint('movies', __name__, template_folder='../../templates')

from . import routes  # noqa: E402,F401
