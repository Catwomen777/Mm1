from flask import Blueprint

product_inventory_bp = Blueprint('product_inventory_bp', __name__)

from . import routes