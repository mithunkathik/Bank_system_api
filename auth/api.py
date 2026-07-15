from flask import Blueprint, request, jsonify
from auth.schemas import RegisterSchema, LoginSchema
from auth.service import AuthService

auth_bp = Blueprint("auth", __name__)
register_schema = RegisterSchema()
login_schema = LoginSchema()

@auth_bp.route("/create", methods = ["POST"])
def register():
    response, status = AuthService.register(request.json)
    return jsonify(response), status

@auth_bp.route("/login", methods = ["POST"])
def login():
    errors = login_schema.validate(request.json)
    if errors:
        return jsonify(errors), 400
    response, status = AuthService.login(request.json)
    return jsonify(response), status