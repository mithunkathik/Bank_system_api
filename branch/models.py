from common.extensions import db
import uuid
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime

class Branch(db.Model):
    __tablename__ = 'branch'
    branch_id = db.Column(UUID(as_uuid = True), primary_key = True, default = uuid.uuid4)
    bank_name = db.Column(db.String(100), nullable = True, default = "State Bank Of India")
    branch_name = db.Column(db.String(100), nullable = False)
    branch_address = db.Column(db.String(255), nullable = False)
    ifsc_code = db.Column(db.String(15), unique = True, nullable = False)
    created_at = db.Column(db.DateTime, default = datetime.utcnow)
    update_at = db.Column(db.DateTime, default = datetime.utcnow, onupdate = datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default = False)