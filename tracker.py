import csv
import os
import matplotlib.pyplot as plt
from datetime import datetime
from collections import defaultdict

# --- Configuration ---
FILE_NAME = "expenses.csv"
HEADERS = ["Date", "Category", "Amount", "Description"]


def initialize_csv():
    """Ensures the data file exists with proper headers."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)


def add_expense():
    """Takes input, validates it, and appends to the CSV."""
    print("\n" + "-" * 20)
    print("Add New Entry")
    print("-" * 20)

    date_str = input("Date (YYYY-MM-DD) [Leave blank for today]: ").strip()
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print("❌ Error: Use YYYY-MM-DD format.")
            return

    category = input("Category (e.g., Food, Rent, Fun): ").strip().capitalize()

    try:
        amount = float(input("Amount ($): "))
        if amount <= 0:
            print("❌ Error: Amount must be positive.")
            return
    except ValueError:
        print("❌ Error: Please enter a valid number.")
        return

    description = input("Description/Notes: ").strip()

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date_str, category, amount, description])

    print(f"✅ Saved: ${amount:.2f} under {category}")


def view_expenses(filter_cat=None):
    """Displays expenses in a table, optionally filtered by category."""
    if not os.path.exists(FILE_NAME):
        print("❌ No data file found.")
        return

    print("\n" + "=" * 75)
    header_text = f"EXPENSE LOG {' - Filter: ' + filter_cat if filter_cat else ''}"
    print(header_text.center(75))
    print("=" * 75)
    print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Description'}")
    print("-" * 75)

    with open(FILE_NAME, mode='r') as file:
        reader = csv.DictReader(file)
        count = 0
        for row in reader:
            if filter_cat and row['Category'].lower() != filter_cat.lower():
                continue
            print(f"{row['Date']:<12} | {row['Category']:<15} | ${float(row['Amount']):<9.2f} | {row['Description']}")
            count += 1

    if count == 0:
        print("No records found.")


def show_summary_and_chart():
    """Logic for totals and Matplotlib visualization."""
    if not os.path.exists(FILE_NAME):
        print("❌ No data available to summarize.")
        return

    category_totals = defaultdict(float)
    monthly_totals = defaultdict(float)
    grand_total = 0

    with open(FILE_NAME, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            amt = float(row['Amount'])
            cat = row['Category']
            month = row['Date'][:7]  # Extracts YYYY-MM

            category_totals[cat] += amt
            monthly_totals[month] += amt
            grand_total += amt

    print("\n" + "📊 QUICK SUMMARY ".center(40, "-"))
    print(f"Total Lifetime Spending: ${grand_total:.2f}")
    print(f"Total Categories: {len(category_totals)}")

    print("\nSpending by Category:")
    for cat, amt in category_totals.items():
        print(f" • {cat:<12} : ${amt:>8.2f}")

    if category_totals:
        print("\n📈 Generating visualization...")
        plot_chart(category_totals)


def plot_chart(data_dict):
    """Draws a clean bar chart."""
    plt.style.use('ggplot')  # Makes the chart look professional
    names = list(data_dict.keys())
    values = list(data_dict.values())

    plt.figure(figsize=(10, 6))
    plt.bar(names, values, color='teal')
    plt.title("Spending Breakdown by Category", fontsize=15)
    plt.xlabel("Category")
    plt.ylabel("Amount Spent ($)")

    # Label the bars
    for i, v in enumerate(values):
        plt.text(i, v + (max(values) * 0.01), f'${v:.2f}', ha='center', fontweight='bold')

    plt.tight_layout()
    print("💡 Note: Close the chart window to return to the menu.")
    plt.show()


def main():
    initialize_csv()
    while True:
        print("\n" + " MAIN MENU ".center(40, "="))
        print("1. ➕ Add New Expense")
        print("2. 📑 View All Expenses")
        print("3. 🔍 Filter by Category")
        print("4. 📊 Financial Summary & Chart")
        print("5. 🚪 Exit")

        choice = input("\nSelect Option: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            cat = input("Enter category to filter by: ")
            view_expenses(filter_cat=cat)
        elif choice == '4':
            show_summary_and_chart()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("❌ Invalid input.")


if __name__ == "__main__":
    main()