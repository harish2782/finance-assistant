import os
from flask import Flask, redirect, url_for
from config import Config
from models import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize SQLAlchemy database
    db.init_app(app)

    # Register blueprints (routes)
    from routes.auth_routes import auth_bp
    from routes.dashboard_routes import dashboard_bp
    from routes.income_routes import income_bp
    from routes.expense_routes import expense_bp
    from routes.budget_routes import budget_bp
    from routes.report_routes import report_bp
    from routes.assistant_routes import assistant_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(income_bp)
    app.register_blueprint(expense_bp)
    app.register_blueprint(budget_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(assistant_bp)

    # Default route redirects to dashboard or landing index
    @app.route('/')
    def index():
        from flask import session
        if 'user_id' in session:
            return redirect(url_for('dashboard.view_dashboard'))
        return redirect(url_for('auth.landing'))

    # Build database tables if they do not exist
    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
