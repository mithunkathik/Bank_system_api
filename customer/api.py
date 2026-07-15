from flask import Blueprint, request, jsonify
from customer.service import CustomerService
from common.role_required import auth_required, customer_required

customer_bp = Blueprint('customer', __name__)

@customer_bp.route('/profile', methods = ["GET"])
@auth_required()
@customer_required()
def profile():
    profile, status = CustomerService.profile()
    return jsonify(profile), status

@customer_bp.route('/profile/update', methods = ["PATCH"])
@auth_required()
@customer_required()
def update(): 
    update_customer, status = CustomerService.update(request.json)
    return jsonify(update_customer), status

@customer_bp.route('/delete', methods = ["DELETE"])
@auth_required()
@customer_required()
def delete(): 
    delete_customer, status = CustomerService.delete()
    return jsonify(delete_customer), status
