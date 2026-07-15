from common.extensions import db
import uuid
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime

class Customer(db.Model):
    __tablename__ = 'customers'

    customer_id = db.Column(UUID(as_uuid = True), primary_key = True, default = uuid.uuid4)
    customer_name = db.Column(db.String(80), nullable = False)
    mail_id = db.Column(db.String(120), unique = True, nullable = False)
    password = db.Column(db.String(355), nullable = False)
    address = db.Column(db.String(255))
    contact = db.Column(db.String(10), unique = True)
    aadhaar = db.Column(db.String(12), unique = True)
    created_at = db.Column(db.DateTime, default = datetime.utcnow)
    update_at = db.Column(db.DateTime, default = datetime.utcnow, onupdate = datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default = False)