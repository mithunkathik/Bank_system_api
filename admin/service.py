from flask_jwt_extended import create_access_token, create_refresh_token, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from common.extensions import db
from admin.models import Admin
from customer.models import Customer
from account.models import Account
from branch.models import Branch
from account.schemas import AccountSchema
from customer.schemas import CustomerSchema
from branch.schemas import BranchDetailSchema

accounts_schema = AccountSchema(many = True)
customers_schema = CustomerSchema(many = True)
branch_schema = BranchDetailSchema(many = True)

class AdminService:
    def register(data):
        try:
            existing = Admin.query.filter_by(username = data["username"]).first()
            if existing:
                return {"status_code": 400, "message": "Username already exists"}, 400
            if len(data["password"]) < 8:
                return {"status_code": 400, "message": "Password have minimum 8 Characters"}, 400
            admin = Admin(
                username = data["username"],
                password = generate_password_hash(data["password"]))
            db.session.add(admin)
            db.session.commit()
            return {"status_code": 201, "message": "Admin Created successfully"}, 201
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def login(data):
        try:
            admin = Admin.query.filter_by(username = data['username']).first()
            if not admin:
                return {'status_code':400, 'message':'Invalid Admin Username', 'data':{}}, 400
            if not check_password_hash(admin.password, data['password']):
                return {'status_code':400, 'message':'Invaild Creadentials', 'data':{}}, 400
            access_token = create_access_token(identity = {'admin_id':str(admin.admin_id), 'role':'ADMIN'})
            refresh_token = create_refresh_token(identity = {'admin_id':str(admin.admin_id), 'role':'ADMIN'})
            return {'status_code':200, 'message':'Admin Login Successfully', 'data':{'access_token':access_token, 'refresh_token':refresh_token}}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def customers(): 
        try:
            customers = Customer.query.join(Account, Customer.customer_id == Account.customer_id).join(Branch, Branch.branch_id == Account.branch_id).add_columns(Customer.customer_id, Customer.customer_name, Customer.mail_id, Customer.contact, Customer.aadhaar, Account.account_number, Account.balance, Account.account_type, Account.account_status, Branch.bank_name, Branch.ifsc_code).filter(Customer.customer_id == Account.customer_id, Customer.is_deleted == False)
            customer_detail = customers_schema.dump(customers)
            account_detail = accounts_schema.dump(customers)
            branch_detail = branch_schema.dump(customers)
            customers_data = {}
            for customer in customers:
                data = {'customer_name':customer.customer_name,
                'mail_id':customer.mail_id,
                'contact':customer.contact,
                'aadhaar':customer.aadhaar,
                'account_number':customer.account_number,
                'balance':customer.balance,
                'account_type':customer.account_type,
                'account_status':customer.account_status,
                'Bank_name':customer.bank_name,
                'ifsc_code':customer.ifsc_code}
                customers_data[f'{customer.customer_id}'] = data
            return {'status_code':200, 'message':'Successfully Retrieved', 'data':customers_data}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def accounts(): 
        try:
            accounts = Account.query.filter_by(is_deleted = False).all()
            return {'status_code':200, 'message':'Successfully Retrieved', 'data':accounts_schema.dump(accounts)}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def freeze(account_number):
        account = Account.query.filter_by(account_number = account_number, is_deleted = False).first()
        if not account:
            return {'status_code': 400, 'message':'Invalid Account No','data':{}}, 400
        if account.account_status == 'FROZEN':
            return {'status_code': 400, 'message':'Account is Already Freezed','data':{}}, 400    
        account.account_status = 'FROZEN'
        db.session.commit()
        return {'status_code': 200, 'message':'Account Successfully Freezed','data':{}}, 200

    def activate(account_number):
        account = Account.query.filter_by(account_number = account_number, is_deleted = False).first()
        if not account:
            return {'status_code': 400, 'message':'Invalid Account No','data':{}}, 400
        if account.account_status == 'ACTIVE':
            return {'status_code': 400, 'message':'Account is Already Active','data':{}}, 400
        account.account_status = 'ACTIVE'
        db.session.commit()
        return {'status_code': 200, 'message':'Account Successfully Activated','data':{}}, 200

    def refresh_token():
        current_user = get_jwt_identity()
        new_access_token = create_access_token(identity = current_user)
        return {'status_code': 200, 'message':'Account Successfully Activated','data':{'access_token':new_access_token}}, 200