import os
from app import create_app
from models import db
from models.user import User
from models.transaction import Transaction
from models.budget import Budget
from utils.helpers import get_current_month
from utils.analytics import get_financial_summary, get_category_spending
from utils.recommendations import generate_insights

def run_tests():
    print("=== STARTING TECHNICAL VERIFICATION ===")
    
    # 1. Initialize Flask app with testing configuration (in-memory SQLite db to prevent clutter)
    app = create_app()
    app.config['TESTING'] = True
    # Use in-memory SQLite database for test runs
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        # Re-create all tables in the memory db
        db.drop_all()
        db.create_all()
        print("[1/5] Database tables initialized in memory.")

        # 2. Test User Model & Password Hashing
        user = User(username="testuser", email="testuser@example.com")
        user.set_password("secure_password_123")
        db.session.add(user)
        db.session.commit()
        
        # Verify db retrieval
        user_from_db = User.query.filter_by(username="testuser").first()
        assert user_from_db is not None, "Failed to retrieve user from database"
        assert user_from_db.check_password("secure_password_123"), "Password check failed for correct password"
        assert not user_from_db.check_password("wrong_password"), "Password check passed for incorrect password"
        print("[2/5] User model validations & PBKDF2 hashing functions passed.")

        # 3. Test Transactions & Category Mappings
        current_month = get_current_month()
        
        # Add cash inflow (Income)
        income_tx = Transaction(
            user_id=user.id,
            type='income',
            category='Salary',
            amount=5000.0,
            description='Test paycheck',
            date=user.transactions[0].date if False else None # SQLAlchemy default to date.today()
        )
        
        # Add cash outflows (Expenses)
        food_tx = Transaction(
            user_id=user.id,
            type='expense',
            category='Food',
            amount=150.0,
            description='Groceries'
        )
        
        shopping_tx = Transaction(
            user_id=user.id,
            type='expense',
            category='Shopping',
            amount=300.0,
            description='New shoes'
        )

        entertainment_tx = Transaction(
            user_id=user.id,
            type='expense',
            category='Entertainment',
            amount=100.0,
            description='Cinema ticket'
        )

        db.session.add_all([income_tx, food_tx, shopping_tx, entertainment_tx])
        db.session.commit()
        
        # Verify totals retrieve
        assert len(user.transactions) == 4, f"Expected 4 transactions, got {len(user.transactions)}"
        print("[3/5] Income & expense transactions logged and mapped successfully.")

        # 4. Test Analytics Calculations
        summary = get_financial_summary(user.id, current_month)
        assert summary['total_income'] == 5000.0, f"Expected 5000.0 income, got {summary['total_income']}"
        assert summary['total_expenses'] == 550.0, f"Expected 550.0 expenses, got {summary['total_expenses']}"
        assert summary['total_savings'] == 4450.0, f"Expected 4450.0 savings, got {summary['total_savings']}"
        assert summary['top_category'] == 'Shopping', f"Expected Shopping as top category, got {summary['top_category']}"
        assert summary['top_category_amount'] == 300.0, f"Expected $300 Shopping amount, got {summary['top_category_amount']}"
        print("[4/5] Analytics sums, calculations and top category lookups passed.")

        # 5. Test Budgets, Alerts, and Rule-based recommendations
        # Set monthly Food budget of 100 which should trigger warning because spent is 150
        food_budget = Budget(
            user_id=user.id,
            category='Food',
            budget_amount=100.0,
            month=current_month
        )
        
        # Set shopping budget of 500 which is within limits
        shopping_budget = Budget(
            user_id=user.id,
            category='Shopping',
            budget_amount=500.0,
            month=current_month
        )
        
        db.session.add_all([food_budget, shopping_budget])
        db.session.commit()

        # Recalculate summary to inspect budget alert warning lists
        updated_summary = get_financial_summary(user.id, current_month)
        alerts = updated_summary['budget_alerts']
        
        assert len(alerts) == 1, f"Expected exactly 1 budget breach alert, got {len(alerts)}"
        assert alerts[0]['category'] == 'Food', f"Expected Food budget alert, got {alerts[0]['category']}"
        assert alerts[0]['over_by'] == 50.0, f"Expected Food overage of $50, got {alerts[0]['over_by']}"

        # Test assistant recommendations rules engine
        insights = generate_insights(user.id, current_month)
        
        # Ensure budget breach warning prints
        budget_breached_insight = any("you exceeded your food budget" in ins['message'].lower() for ins in insights)
        assert budget_breached_insight, "Failed to generate food limit exceed recommendation"

        # Ensure low-savings warning does NOT print because savings rate is excellent (4450 saved out of 5000 earned -> 89.0%)
        low_savings_insight = any("savings are low" in ins['message'].lower() for ins in insights)
        assert not low_savings_insight, "Flashed incorrect low savings warning under rich conditions"
        
        print("[5/5] Budget overruns alerts & rule-based assistant advice engine checks passed.")
        
    print("=== ALL VERIFICATION CHECKS PASSED SUCCESSFULLY ===")

if __name__ == '__main__':
    run_tests()
