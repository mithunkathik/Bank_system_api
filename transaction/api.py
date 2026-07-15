from flask import Blueprint, request, jsonify
from common.role_required import admin_required, auth_required, customer_required
from transaction.service import TransactionService

transaction_bp = Blueprint('transaction', __name__)

@transaction_bp.route('/deposit', methods = ["POST"])
@auth_required()
@customer_required()
def deposit():
    deposit_detail, status = TransactionService.deposit(request.json)
    return jsonify(deposit_detail), status

@transaction_bp.route('/withdraw', methods = ["POST"])
@auth_required()
@customer_required()
def withdraw():
    withdraw_detail, status = TransactionService.withdraw(request.json)
    return jsonify(withdraw_detail), status

@transaction_bp.route('/transfer', methods = ["POST"])
@auth_required()
@customer_required()
def transfer():
    transfer_detail, status = TransactionService.transfer(request.json)
    return jsonify(transfer_detail), status

@transaction_bp.route('account/transactions', methods = ["GET"])
@auth_required()
@customer_required()
def account_transactions_history():
    account_history, status = TransactionService.account_history()
    return jsonify(account_history), status

@transaction_bp.route('/transactions', methods = ["GET"])
@auth_required()
@admin_required()
def transactions_history():
    transaction_history, status = TransactionService.history()
    return jsonify(transaction_history), status