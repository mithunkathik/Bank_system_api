import random
from flask_jwt_extended import get_jwt_identity
from common.extensions import db
from account.models import Account
from customer.models import Customer
from branch.models import Branch
from account.schemas import AccountSchema, AccountDetailSchema
from branch.schemas import BranchDetailSchema

account_schema = AccountSchema()
account_detail_schema = AccountDetailSchema(many = True)
branch_detail_schema = BranchDetailSchema(many = True)
accounts_schema = AccountSchema(many = True)

class AccountService:
    def account_number():
        while True:
            number = random.randint(100000000000, 999999999999)
            if not Account.query.filter_by(account_number = number).first(): 
                return number

    def create(data):
        try:
            customer = Customer.query.filter_by(mail_id = data['mail_id']).first()
            branch = Branch.query.filter_by(ifsc_code = data['ifsc_code']).first()
            if not branch:
                return None, 'Invalid IFSC Code'
            accounts = Account.query.filter_by(customer_id = customer.customer_id, branch_id = branch.branch_id, is_deleted = False).all()
            account = Account(customer_id = customer.customer_id, branch_id = branch.branch_id, account_number = AccountService.account_number(), account_type = data['account_type'], balance = 0)
            db.session.add(account)
            db.session.commit()
            return account_schema.dump(account), None
        except Exception as e:
            return None, e

    def my_account():
        try:
            user = get_jwt_identity()
            account = Account.query.filter_by(customer_id = user['customer_id'], is_deleted = False).all()
            branch = Branch.query.filter_by(branch_id = account[0].branch_id, is_deleted = False).all()
            data = account_detail_schema.dump(account) + branch_detail_schema.dump(branch)
            return data, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500
        
    def update(account_number, data):
        try:
            account = Account.query.filter_by(account_number = account_number, is_deleted = False).first()
            if not account:
                return {'status_code': 400, 'message':'Invalid Account No','data':{}}, 400
            for field in ['account_type', 'branch_id']:
                if field in data:
                    setattr(account, field, data[field]) 
            db.session.add(account)
            db.session.commit()
            return {'status_code':200, 'message':'Account Details Update Successfully', 'data':account_schema.dump(account)}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def close(account_number):
        try :
            account = Account.query.filter_by(account_number = account_number).first()
            if not account:
                return 'Invalid Account Number', 400
            if account.is_deleted == True:
                return 'Account Already Deleted', 400
            account.is_deleted = True
            db.session.commit()
            return "Account Deleted Successfully", 200
        except Exception as e:
            return e, 500