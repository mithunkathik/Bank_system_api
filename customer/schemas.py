from marshmallow import Schema, fields

class CustomerSchema(Schema):
    customer_id = fields.UUID(dump_only = True)
    customer_name = fields.Str()
    mail_id = fields.Email()
    address = fields.Str()
    contact = fields.Str()
    aadhaar = fields.Str()