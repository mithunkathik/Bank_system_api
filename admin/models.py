from common.extensions import db
import uuid
from sqlalchemy.dialects.postgresql import UUID
from werkzeug.security import generate_password_hash

class Admin(db.Model):
    __tablename__ = 'admins'
    
    admin_id = db.Column(UUID(as_uuid = True), primary_key = True, default = uuid.uuid4)
    username = db.Column(db.String(100), unique = True, nullable = False)
    password = db.Column(db.String(255), nullable = False)
    role = db.Column(db.String(20), default = 'ADMIN')