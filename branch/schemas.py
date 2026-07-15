from marshmallow import Schema, fields

class BranchSchema(Schema):
    branch_id = fields.UUID(dump_only = True)
    bank_name = fields.Str(load_default = "State Bank Of India")
    branch_name = fields.Str(required = True)
    branch_address = fields.Str(required = True)
    ifsc_code = fields.Str(required = True)

class BranchDetailSchema(Schema):
    bank_name = fields.Str()
    branch_name = fields.Str()
    ifsc_code = fields.Str()