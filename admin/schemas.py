from marshmallow import Schema, fields, validate

class AdminRegisterSchema(Schema):
    username = fields.Str(required = True)
    password = fields.Str(required = True, validate = validate.Length(min = 8)) 

class AdminLoginSchema(Schema):
    username = fields.Str(required = True)
    password = fields.Str(required = True)