import jwt
from functools import wraps
from datetime import datetime
from flask import jsonify, request, current_app
from flask_jwt_extended import get_jwt, verify_jwt_in_request

def admin_required():
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            data = claims['sub']
            if data['role'] == 'ADMIN':
                return fn(*args, **kwargs)
            else:
                return jsonify({'status_code':401, "message": "Permission Denied", "data": {}}), 401
        return decorator
    return wrapper

def customer_required():
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            data = claims['sub']
            if data['role'] == 'CUSTOMER':
                return fn(*args, **kwargs)
            else:
                return jsonify({'status_code':401, "message": "Token is invalid", "data": {}}), 401
        return decorator
    return wrapper

def auth_required():
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            token = None
            if "Authorization" in request.headers:
                token = request.headers["Authorization"].split(" ")[1]
            if not token:
                return {'status_code':401, "message": "Authentication Token is missing!", "data": {}}, 401
            try:
                data = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms = "HS256", options = {"verify_signature": False})
                now = datetime.now()
                target_time = int(now.timestamp())
                if data['exp'] < target_time:
                    return {'status_code':401, "message": "Token Expired", "data": {}}, 401
                verify_jwt_in_request()
            except Exception as e:
                return {'status_code':500, "message": "Token is invalid", "data": {}}, 500
            return fn(*args, **kwargs)
        return wrapper
    return decorator