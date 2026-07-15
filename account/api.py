from flask import Blueprint, request, jsonify
from common.role_required import admin_required, customer_required, auth_required
from account.service import AccountService

account_bp = Blueprint('account', __name__)

@account_bp.route('admin/account/update/<int:account_number>', methods = ["PATCH"])
@auth_required()
@admin_required()
def update(account_number): 
    update_account, status = AccountService.update(account_number, request.json)
    return jsonify(update_account), status

@account_bp.route('admin/account/delete/<int:account_number>', methods = ["DELETE"])
@auth_required()
@admin_required()
def close(account_number): 
    closed, status = AccountService.close(account_number)
    return jsonify({'status_code': status, 'Message':closed, 'data':{}}), status