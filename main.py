from flask import Flask
from common.config import Config
# from config import Config
from common.extensions import db, jwt, migrate
from auth import auth_bp
from admin import admin_bp
from branch import branch_bp
from customer import customer_bp
from account import account_bp
from transaction import transaction_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.json.sort_keys = False

    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(auth_bp, url_prefix = "/api/auth")
    app.register_blueprint(customer_bp, url_prefix = "/api/customer")
    app.register_blueprint(branch_bp, url_prefix = "/api")
    app.register_blueprint(account_bp, url_prefix = "/api")
    app.register_blueprint(transaction_bp, url_prefix = "/api")
    app.register_blueprint(admin_bp, url_prefix = "/api")

    @app.route("/", methods = ["GET"])
    def home():
        return {"application":"Banking Management System", "version":"1.0.0", "status":"Running"}
        
    with app.app_context():
        db.create_all()
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug = True, host = "0.0.0.0", port = 5000)