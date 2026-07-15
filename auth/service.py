from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, create_refresh_token
from common.extensions import db
from customer.models import Customer
from account.service import AccountService
from customer.schemas import CustomerSchema

customer_schema = CustomerSchema()

class AuthService:
    def register(data):
        try:
            existing_mail = Customer.query.filter_by(mail_id = data["mail_id"]).first()
            existing_contact = Customer.query.filter_by(contact = data["contact"]).first()
            existing_aadhaar = Customer.query.filter_by(aadhaar = data["aadhaar"]).first()
            if existing_mail:
                return {'status_code':400, 'message': 'Email already exists'}, 400
            if len(data["password"]) < 8:
                return {"status_code": 400, "message": "Password have minimum 8 Characters"}, 400
            if existing_contact:
                return {'status_code':400, 'message': 'Contact Number already exists'}, 400
            if len(data["contact"]) > 10 or len(data["contact"]) < 10:
                return {'status_code':400, 'message': 'Contact Number Must be 10 Digit'}, 400
            if existing_aadhaar:
                return {'status_code':400, 'message': 'Aadhaar Number already exists'}, 400
            if len(data["aadhaar"]) > 12 or len(data["aadhaar"]) < 12:
                return {'status_code':400, 'message': 'Aadhaar Number Must be 12 Digit'}, 400
            customer = Customer(
                customer_name = data["customer_name"],
                mail_id = data["mail_id"],
                password = generate_password_hash(data["password"]),
                address = data["address"],
                contact = data["contact"],
                aadhaar = data["aadhaar"])
            db.session.add(customer)
            customer_account, error = AccountService.create(data)
            if error:
                db.session.rollback()
                return {'status_code':400, 'message':f'{error}', 'data':{}}, 400
            db.session.commit()
            data = dict(customer_schema.dump(customer), **customer_account)
            return {'status_code':201, 'message': 'Customer registered successfully', 'data':data}, 201
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def login(data):
        try:
            customer = Customer.query.filter_by(mail_id = data["mail_id"], is_deleted = False).first()
            if not customer:
                return {'status_code':401, 'message': 'Invalid Mail ID'}, 401
            if not check_password_hash(customer.password, data["password"]):
                return {'status_code':401, 'message': 'Invalid credentials'}, 401
            access_token = create_access_token(identity = {"customer_id": str(customer.customer_id), "email": str(customer.mail_id), "role": "CUSTOMER"})
            refresh_token = create_refresh_token(identity = {"customer_id": str(customer.customer_id), "email": str(customer.mail_id), "role": "CUSTOMER"})
            return {'status_code':200, 'message':'Login Successfully','data':{'access_token': access_token, 'refresh_token': refresh_token}}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500