from marshmallow import Schema, fields

class AccountSchema(Schema):
    account_id = fields.UUID(dump_only = True)
    branch_id = fields.UUID(required = True)
    account_number = fields.Integer(dump_only = True)
    balance = fields.Float(dump_only = True)
    account_type = fields.Str(required = True)
    account_status = fields.Str(dump_only = True)

class AccountDetailSchema(Schema):
    account_number = fields.Integer(dump_only = True)
    balance = fields.Float(dump_only = True)
    account_type = fields.Str(required = True)
    account_status = fields.Str(dump_only = True)