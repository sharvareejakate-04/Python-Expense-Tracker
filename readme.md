# Expense Tracker CLI Application

A simple, interactive Command Line Interface (CLI) tool built in Python to manage daily expenses. This project was developed as part of my internship task.

## 🚀 Features
* **Add Expenses:** Log daily spending with dates, descriptions, and categories.
* **View History:** Display all recorded expenses in a clean tabular format.
* **Category Filtering:** Search for specific types of spending (e.g., Food, Transport).
* **Data Persistence:** Automatically saves data to a CSV file so your info isn't lost.

## 🛠️ How to Use
1. **Run the application:**
   ```bash
   python tracker.py
   Follow the prompts:

Enter 1 to add an expense.

Press Enter on the date field to use today's date automatically.

Enter the description (e.g., "Buy Milk"), the amount, and the category.

📸 Sample Output
When you run the script, the workflow looks like this:

============== MAIN MENU ===============
1. ➕ Add New Expense
2. 📑 View All Expenses
...
Select Option: 1

Date (YYYY-MM-DD) [Leave blank for today]: 
Description: Buy Milk
Amount: 50
Category: Groceries
✅ Expense added successfully!