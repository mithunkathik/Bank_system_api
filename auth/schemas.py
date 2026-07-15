from marshmallow import Schema, fields, validate

class RegisterSchema(Schema):
    customer_name = fields.Str(required = True)
    mail_id = fields.Email(required = True)
    password = fields.Str(required = True, validate = validate.Length(min = 8))
    address = fields.Str(required = True)
    contact = fields.Str(required = True)
    aadhaar = fields.Integer(required = True)

class LoginSchema(Schema):
    mail_id = fields.Email(required = True)
    password = fields.Str(required = True)