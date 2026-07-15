from flask_jwt_extended import get_jwt_identity
from common.extensions import db
from account.models import Account
from branch.models import Branch
from transaction.models import Transaction
from transaction.schemas import WithdrawlTransactionSchema, DepositTransactionSchema, TransferTransactionSchema

deposit_transaction_schema = DepositTransactionSchema()
withdrawl_transaction_schema = WithdrawlTransactionSchema()
transfer_transaction_schema = TransferTransactionSchema()
transactions_schema = TransferTransactionSchema(many = True)

class TransactionService:
    def my_account():
        user = get_jwt_identity()
        return Account.query.filter_by(customer_id = user['customer_id'], is_deleted = False).first()

    def deposit(data):
        try:
            account = TransactionService.my_account()
            print(account)
            amount = float("{:.2f}".format(data['amount']))
            receiver_account = Account.query.filter_by(account_number = data['account_number'], is_deleted = False).first()
            if not receiver_account:
                return {'status_code':400, 'message':'Invalid Account Number', 'data':{}}, 400
            branch =  Branch.query.filter_by(branch_id = receiver_account.branch_id).first()
            if not (account.account_number == receiver_account.account_number):
                return {'status_code':401, 'message':'Permission Denied', 'data':{}}, 401
            if receiver_account.account_status == 'FROZEN':
                return {'status_code':400, 'message':'Account Freezed and Trasaction Incompleted', 'data':{}}, 400
            receiver_account.balance += amount
            transaction = Transaction(sender_account_number = data.get('account_number'), receiver_account_number = data.get('account_number'), amount = amount, transaction_type = 'DEPOSIT', remark = data.get('remark'))
            db.session.add(transaction)
            db.session.commit()
            branch_detail = {'bank_name':branch.bank_name, 'branch_name':branch.branch_name, 'ifsc_code':branch.ifsc_code}
            data = dict(branch_detail, **deposit_transaction_schema.dump(transaction))
            return {'status_code':200, 'message':f'the Amount {amount} Deposit Successfully', 'data':data}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def withdraw(data):
        try:
            account = TransactionService.my_account()
            amount = float("{:.2f}".format(data['amount']))
            receiver_account = Account.query.filter_by(account_number = data['account_number'], is_deleted = False).first()
            if not receiver_account:
                return {'status_code':400, 'message':'Invalid Account Number', 'data':{}}, 400
            branch =  Branch.query.filter_by(branch_id = receiver_account.branch_id).first()
            if not (account.account_number == receiver_account.account_number):
                return {'status_code':401, 'message':'Permission Denied', 'data':{}}, 401
            if receiver_account.account_status == 'FROZEN':
                return {'status_code':400, 'message':'Account Freezed and Trasaction Incompleted', 'data':{}}, 400
            if receiver_account.balance < amount: 
                return ({'status_code':400, 'Message':'Insufficient balance', 'data':{}}), 400
            receiver_account.balance -= amount
            transaction = Transaction(sender_account_number = data.get('account_number'), receiver_account_number = data.get('account_number'), amount = amount, transaction_type = 'WITHDRAW', remark = data.get('remark'))
            db.session.add(transaction)
            db.session.commit()
            branch_detail = {'bank_name':branch.bank_name, 'branch_name':branch.branch_name, 'ifsc_code':branch.ifsc_code}
            data = dict(branch_detail, **withdrawl_transaction_schema.dump(transaction))
            return {'status_code':200, 'message':f'the Amount {amount} Withdrawn Successfully', 'data':data}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def transfer(data):
        try:
            sender_account = TransactionService.my_account()
            receiver_account = Account.query.filter_by(account_number = data['receiver_account_number'], is_deleted = False).first()
            amount = float("{:.2f}".format(data['amount']))
            if not receiver_account or not sender_account:
                return {'status_code':400, 'message':'Invalid Account Number', 'data':{}}, 400
            branch =  Branch.query.filter_by(branch_id = receiver_account.branch_id).first()
            if sender_account.account_status == 'FROZEN':
                return {'status_code':400, 'message':'Sender Account Freezed and Trasaction Incompleted', 'data':{}}, 400
            if receiver_account.account_status == 'FROZEN':
                return {'status_code':400, 'message':'Receiver Account Freezed and Trasaction Incompleted', 'data':{}}, 400
            if sender_account.balance < amount: 
                return ({'status_code':400, 'Message':'Insufficient balance', 'data':{}}), 400
            sender_account.balance -= amount
            receiver_account.balance += amount
            transaction = Transaction(sender_account_number = sender_account.account_number, receiver_account_number = receiver_account.account_number, amount = amount, transaction_type = 'TRANSFER', remark = data.get('remark'))
            db.session.add(transaction)
            db.session.commit()
            branch_detail = {'bank_name':branch.bank_name, 'branch_name':branch.branch_name, 'ifsc_code':branch.ifsc_code}
            data = dict(branch_detail, **transfer_transaction_schema.dump(transaction))
            return {'status_code':200, 'message':f'the Amount {amount} Transfered Successfully', 'data':data}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def account_history():
        try:
            account = TransactionService.my_account()
            transaction = Transaction.query.filter((Transaction.sender_account_number == account.account_number)|(Transaction.receiver_account_number == account.account_number)).all()
            return {'status_code':200, 'message':'the Account History Retreived Successfully', 'data':transactions_schema.dump(transaction)}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500
        
    def history():
        try:
            transactions = Transaction.query.all()
            return {'status_code':200, 'message':'the Transaction History Retreived Successfully', 'data':transactions_schema.dump(transactions)}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500