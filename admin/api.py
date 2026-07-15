from flask import Blueprint, request, jsonify
from admin.service import AdminService
from flask_jwt_extended import jwt_required
from common.role_required import admin_required, auth_required
from admin.schemas import AdminRegisterSchema

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin/register', methods = ["POST"])
@auth_required()
@admin_required()
def register():
    response, status = AdminService.register(request.json)
    return jsonify(response), status

@admin_bp.route('/admin/login', methods = ["POST"])
def login():
    login_detail, status = AdminService.login(request.json)
    if not login_detail:
        return jsonify({'message':'Invalid'}), 401
    else:
        return jsonify(login_detail), status

@admin_bp.route('/customers', methods = ["GET"])
@auth_required()
@admin_required()
def customers():
    customers, status = AdminService.customers()
    return jsonify(customers), status

@admin_bp.route('/admin/accounts', methods = ["GET"])
@auth_required()
@admin_required()
def accounts():
    accounts, status = AdminService.accounts()
    return jsonify(accounts), status

@admin_bp.route('/admin/account/freeze/<int:account_number>', methods = ["PATCH"])
@auth_required()
@admin_required()
def freeze(account_number):
    freeze, status = AdminService.freeze(account_number)
    return jsonify(freeze), status
 
@admin_bp.route('/admin/account/activate/<int:account_number>', methods = ["PATCH"])
@auth_required()
@admin_required()
def activate(account_number):
    activate, status = AdminService.activate(account_number)
    return jsonify(activate), status

@admin_bp.route('/refresh', methods=['GET'])
@jwt_required(refresh = True)
def refresh():
    refresh_token, status = AdminService.refresh_token()
    return jsonify(refresh_token), status