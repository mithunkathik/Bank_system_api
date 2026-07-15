from flask_jwt_extended import get_jwt_identity
from customer.models import Customer
from account.models import Account
from common.extensions import db
from customer.schemas import CustomerSchema
from account.service import AccountService
from collections import ChainMap

customer_schema = CustomerSchema()

class CustomerService:
    def profile():
        user = get_jwt_identity()
        customer = Customer.query.filter_by(customer_id = user['customer_id'], is_deleted = False).first()
        customer_account, status = AccountService.my_account()
        if not customer:
            return {'status_code': 400, 'message':'Invalid Customer','data':{}}, 400
        account_details = dict(ChainMap(*customer_account))
        data = dict(customer_schema.dump(customer), **account_details)
        return {'status_code': 200, 'message':'Customer Details','data':data}, 200 

    def update(data):
        try:
            user = get_jwt_identity()
            customer = Customer.query.filter_by(customer_id = user['customer_id'], is_deleted = False).first()
            if not customer:
                return {'status_code': 400, 'message':'Invalid Customer','data':{}}, 400
            for field in ['customer_name','address','contact']:
                if field in data:
                    if 'contact' in data:
                        existing_contact = Customer.query.filter_by(contact = data["contact"]).first()
                        if existing_contact:
                            return {'status_code':400, 'message': 'Contact Number already exists'}, 400
                    setattr(customer, field, data[field]) 
                db.session.commit()
                return {'status_code':200, 'message':'Customer Details Updated Successfully', 'data':customer_schema.dump(customer)}, 200
            else:
                return {'status_code':401, 'message':'This Field Not Editable', 'data':{}}, 401
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500
            
    def delete():
        try:
            user = get_jwt_identity()
            customer = Customer.query.filter_by(customer_id = user['customer_id']).first()
            if not customer:
                return {'status_code': 400, 'message':'Invalid Customer','data':{}}, 400
            if customer.is_deleted == True:
                return {'status_code': 400, 'message':'Customer is Already Deleted pls Contact Admin','data':{}}, 400
            customer.is_deleted = True
            db.session.commit()
            return {'status_code': 200, 'message':'Customer Deleted Successfully','data':{}}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500