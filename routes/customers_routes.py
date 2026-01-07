from flask import Blueprint, jsonify
from controllers import customers_controller

# Create Blueprint for customers routes
customers_bp = Blueprint('customers', __name__)


@customers_bp.route('/customers', methods=['GET'])
def get_all_customers():
    """
    GET /customers - Get all customers
    """
    response, status_code = customers_controller.get_all()
    return jsonify(response), status_code


@customers_bp.route('/customers/<id>', methods=['GET'])
def get_customer_by_id(id):
    """
    GET /customers/<id> - Get a customer by ID
    """
    response, status_code = customers_controller.get_by_id(id)
    return jsonify(response), status_code
