from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, Expense
import os

app = Flask(__name__)
# Allow the GUI to talk to the API even if they are on different 'ports'
CORS(app)

# Configuration for the SQLite database
# This creates a file named 'expenses.db' in the backend folder
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'expenses.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Connect the database to our Flask app
db.init_app(app)

# Step 3: Create the database file if it doesn't exist
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return jsonify({"message": "Expense Tracker API is running!"})

# --- NEW ROUTES START HERE ---

@app.route('/expenses', methods=['GET'])
def get_expenses():
    """Returns a list of all expenses in the database."""
    # 1. Fetch all records from the Expense table
    all_expenses = Expense.query.all()
    
    # 2. Convert each expense object into a dictionary (so it can be JSON)
    results = [exp.to_dict() for exp in all_expenses]
    
    # 3. Send it back to whoever called us
    return jsonify(results)

@app.route('/expenses', methods=['POST'])
def add_expense():
    """Saves a new expense to the database."""
    # 1. Get the data sent by the GUI
    data = request.json
    
    # 2. Extract specific fields from the data
    try:
        new_expense = Expense(
            amount=float(data['amount']),
            category=data['category'],
            date=data['date'],
            note=data.get('note', '') # Use empty string if no note
        )
        
        # 3. Tell the database to add and 'commit' (save) the change
        db.session.add(new_expense)
        db.session.commit()
        
        return jsonify({"message": "Expense added successfully!", "id": new_expense.id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/expenses/<int:id>', methods=['DELETE'])
def delete_expense(id):
    """Deletes an expense from the database by its ID."""
    # 1. Look for the expense in the pantry (DB)
    expense = Expense.query.get(id)
    
    # 2. If it's not there, tell the user
    if not expense:
        return jsonify({"error": "Expense not found"}), 404
        
    # 3. If found, remove it and save
    db.session.delete(expense)
    db.session.commit()
    
    return jsonify({"message": "Expense deleted successfully!"})

# --- NEW ROUTES END HERE ---

if __name__ == '__main__':
    app.run(debug=True, port=5000)
