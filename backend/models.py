from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize the database object. 
# We don't link it to the app yet; we'll do that in app.py
db = SQLAlchemy()

class Expense(db.Model):
    """
    This class represents the 'Expense' table in our database.
    Each variable below is a column in that table.
    """
    id = db.Column(db.Integer, primary_key=True) # Unique ID for each expense
    amount = db.Column(db.Float, nullable=False) # The cost (e.g., 20.50)
    category = db.Column(db.String(50), nullable=False) # e.g., 'Food', 'Travel'
    date = db.Column(db.String(10), nullable=False) # e.g., '2023-10-25'
    note = db.Column(db.String(200)) # Optional description

    def to_dict(self):
        """Helper method to convert the object into a Python dictionary."""
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "note": self.note
        }
