from common.extensions import db
import uuid
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime

class Account(db.Model):
    __tablename__ = 'accounts'
    
    account_id = db.Column(UUID(as_uuid = True), primary_key = True, default = uuid.uuid4)
    customer_id = db.Column(UUID(as_uuid = True), nullable = False)
    branch_id = db.Column(UUID(as_uuid = True), nullable = False)
    account_number = db.Column(db.BigInteger, unique = True, nullable = False)
    balance = db.Column(db.Float,default = 0)
    account_type = db.Column(db.String(20), nullable = False)
    account_status = db.Column(db.String(20), default = 'ACTIVE')
    created_at = db.Column(db.DateTime, default = datetime.utcnow)
    update_at = db.Column(db.DateTime, default = datetime.utcnow, onupdate = datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default = False)