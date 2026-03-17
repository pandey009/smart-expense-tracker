import tkinter as tk
from tkinter import ttk, messagebox
import requests
import matplotlib.pyplot as plt
from collections import defaultdict

class ExpenseTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Expense Tracker")
        self.root.geometry("600x500")
        
        # --- TITLE ---
        self.title_label = tk.Label(root, text="Smart Expense Tracker", font=("Arial", 20, "bold"))
        self.title_label.pack(pady=20)

        # --- INPUT FRAME (Top Part) ---
        self.input_frame = tk.Frame(root)
        self.input_frame.pack(pady=10)

        # Amount Label & Entry
        tk.Label(self.input_frame, text="Amount:").grid(row=0, column=0, padx=5, pady=5)
        self.amount_entry = tk.Entry(self.input_frame)
        self.amount_entry.grid(row=0, column=1, padx=5, pady=5)

        # Category Label & Entry
        tk.Label(self.input_frame, text="Category:").grid(row=1, column=0, padx=5, pady=5)
        self.category_entry = tk.Entry(self.input_frame)
        self.category_entry.grid(row=1, column=1, padx=5, pady=5)

        # Date Label & Entry
        tk.Label(self.input_frame, text="Date (YYYY-MM-DD):").grid(row=2, column=0, padx=5, pady=5)
        self.date_entry = tk.Entry(self.input_frame)
        self.date_entry.grid(row=2, column=1, padx=5, pady=5)

        # Add Button
        self.add_button = tk.Button(root, text="+ Add Expense", command=self.add_expense_logic, bg="#28a745", fg="white", font=("Arial", 12, "bold"))
        self.add_button.pack(pady=5, fill="x", padx=100)

        # Delete Button
        self.delete_button = tk.Button(root, text="🗑 Delete Selected", command=self.delete_expense_logic, bg="#dc3545", fg="white", font=("Arial", 12, "bold"))
        self.delete_button.pack(pady=5, fill="x", padx=100)

        # Visualize Button
        self.chart_button = tk.Button(root, text="📊 Show Spending Chart", command=self.show_chart_logic, bg="#007bff", fg="white", font=("Arial", 12, "bold"))
        self.chart_button.pack(pady=5, fill="x", padx=100)

        # --- SUMMARY FRAME (For Total) ---
        self.summary_frame = tk.Frame(root, bg="#f8f9fa", bd=2, relief="groove")
        self.summary_frame.pack(pady=10, fill="x", padx=20)
        
        self.total_label = tk.Label(self.summary_frame, text="Total Spending: $0.00", font=("Arial", 18, "bold"), fg="#007bff", bg="#f8f9fa")
        self.total_label.pack(pady=10)

        # --- VIEW FRAME (Bottom Part) ---
        self.view_frame = tk.Frame(root)
        self.view_frame.pack(pady=20, fill="both", expand=True)

        # Create a Table (Treeview)
        columns = ("id", "amount", "category", "date", "note")
        self.tree = ttk.Treeview(self.view_frame, columns=columns, show="headings")
        
        # Define Headings
        for col in columns:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=100)

        self.tree.pack(fill="both", expand=True, padx=20)

        self.status_label = tk.Label(root, text="Backend Status: Checking...", fg="gray")
        self.status_label.pack(side="bottom", anchor="w", padx=10)

        # Load data from backend immediately
        self.fetch_expenses()

    def fetch_expenses(self):
        """Calls the GET /expenses API to fill the table."""
        try:
            response = requests.get("http://127.0.0.1:5000/expenses")
            if response.status_code == 200:
                # Clear existing data in the table
                for item in self.tree.get_children():
                    self.tree.delete(item)
                
                # Add new data
                expenses = response.json()
                total = 0
                for exp in expenses:
                    total += exp["amount"]
                    self.tree.insert("", "end", values=(
                        exp["id"], exp["amount"], exp["category"], exp["date"], exp["note"]
                    ))
                
                # Update the Total Label
                self.total_label.config(text=f"Total Spending: ${total:.2f}")
                self.status_label.config(text="Backend Status: Connected", fg="green")
        except:
            self.status_label.config(text="Backend Status: Offline", fg="red")

    def add_expense_logic(self):
        """Sends data from entries to the POST /expenses API."""
        data = {
            "amount": self.amount_entry.get(),
            "category": self.category_entry.get(),
            "date": self.date_entry.get()
        }
        
        # Simple validation
        if not data["amount"] or not data["category"] or not data["date"]:
            messagebox.showwarning("Incomplete", "Please fill in all fields!")
            return

        try:
            response = requests.post("http://127.0.0.1:5000/expenses", json=data)
            if response.status_code == 201:
                messagebox.showinfo("Success", "Expense added to database!")
                self.amount_entry.delete(0, tk.END)
                self.category_entry.delete(0, tk.END)
                self.date_entry.delete(0, tk.END)
                self.fetch_expenses() # Refresh the table
            else:
                messagebox.showerror("Error", f"Failed to add: {response.text}")
        except:
            messagebox.showerror("Error", "Could not connect to Backend server!")

    def delete_expense_logic(self):
        """Gets selection from table and calls DELETE API."""
        # 1. Check if user selected something in the table
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection", "Please select an expense to delete!")
            return
            
        # 2. Get the 'id' from the selected row
        item_values = self.tree.item(selected_item)['values']
        expense_id = item_values[0] # The ID is in the first column
        
        # 3. Ask for confirmation (Are you sure?)
        confirm = messagebox.askyesno("Confirm", f"Are you sure you want to delete expense #{expense_id}?")
        if not confirm:
            return

        # 4. Call the DELETE API
        try:
            url = f"http://127.0.0.1:5000/expenses/{expense_id}"
            response = requests.delete(url)
            if response.status_code == 200:
                messagebox.showinfo("Deleted", "Expense removed!")
                self.fetch_expenses() # Refresh table
            else:
                messagebox.showerror("Error", "Failed to delete from server.")
        except:
            messagebox.showerror("Error", "Connection error!")

    def show_chart_logic(self):
        """Fetches data and displays a Pie Chart of spending by category."""
        try:
            response = requests.get("http://127.0.0.1:5000/expenses")
            expenses = response.json()
            
            if not expenses:
                messagebox.showinfo("No Data", "Add some expenses first to see the chart!")
                return

            # 1. Group spending by category
            # We use a dictionary: {'Food': 150, 'Rent': 1000}
            category_totals = defaultdict(float)
            for exp in expenses:
                category_totals[exp['category']] += exp['amount']

            # 2. Extract labels (categories) and values (amounts)
            labels = list(category_totals.keys())
            values = list(category_totals.values())

            # 3. Create the Pie Chart
            plt.figure(figsize=(8, 6))
            plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
            plt.title("Spending by Category")
            plt.show()

        except Exception as e:
            messagebox.showerror("Chart Error", f"Could not generate chart: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerGUI(root)
    root.mainloop()
