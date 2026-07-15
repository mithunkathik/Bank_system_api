from common.extensions import db
import uuid
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime

class Transaction(db.Model):
    __tablename__ = 'transactions'

    transaction_id = db.Column(UUID(as_uuid = True), primary_key = True, default = uuid.uuid4)
    sender_account_number = db.Column(db.BigInteger)
    receiver_account_number = db.Column(db.BigInteger)
    amount = db.Column(db.Float, nullable = False)
    transaction_type = db.Column(db.String(20), nullable = False)
    transaction_status = db.Column(db.String(20), default = 'SUCCESS')
    remark = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default = datetime.utcnow)