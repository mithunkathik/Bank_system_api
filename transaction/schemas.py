from marshmallow import Schema, fields

class DepositTransactionSchema(Schema):
    transaction_id = fields.UUID(dump_only = True)
    receiver_account_number = fields.Integer(required = True)
    amount = fields.Float(required = True)
    transaction_type = fields.Str(dump_only = True)
    transaction_status = fields.Str(dump_only = True)
    remark = fields.Str()

class WithdrawlTransactionSchema(Schema):
    transaction_id = fields.UUID(dump_only = True)
    sender_account_number = fields.Integer(required = True)
    amount = fields.Float(required = True)
    transaction_type = fields.Str(dump_only = True)
    transaction_status = fields.Str(dump_only = True)
    remark = fields.Str()

class TransferTransactionSchema(Schema):
    transaction_id = fields.UUID(dump_only = True)
    sender_account_number = fields.Integer(required = True)
    receiver_account_number = fields.Integer(required = True)
    amount = fields.Float(required = True)
    transaction_type = fields.Str(dump_only = True)
    transaction_status = fields.Str(dump_only = True)
    remark = fields.Str()