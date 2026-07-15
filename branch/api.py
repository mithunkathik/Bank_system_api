from flask import Blueprint, request, jsonify
from common.role_required import admin_required, auth_required
from branch.service import BranchService

branch_bp = Blueprint('branch', __name__)

@branch_bp.route('/branch/create', methods = ["POST"])
@auth_required()
@admin_required()
def create_branch():
    branch, status = BranchService.create(request.json)
    return jsonify(branch), status

@branch_bp.route('/branches', methods = ["GET"])
@auth_required()
@admin_required()
def all_branch():
    branches_detail, status = BranchService.get_all()
    return jsonify(branches_detail), status

@branch_bp.route('/branch/<uuid:id>', methods = ["GET"])
@auth_required()
@admin_required()
def branch(id):
    branch_detail, status = BranchService.get(id)
    return jsonify(branch_detail), status

@branch_bp.route('/branch/update/<uuid:id>', methods = ["PATCH"])
@auth_required()
@admin_required()
def update_branch(id):
    update_branch, status = BranchService.update(id, request.json)
    return jsonify(update_branch), status

@branch_bp.route('/branch/delete/<uuid:id>', methods = ["DELETE"])
@auth_required()
@admin_required()
def delete_branch(id):
    delete_branch, status = BranchService.delete(id)
    return jsonify(delete_branch), status