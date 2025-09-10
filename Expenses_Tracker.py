import csv
import datetime

FILE_NAME = "expenses.csv"

def add_expense(date, category, amount, note):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, note])
    print("Expense Added Successfully!")

def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses found yet!")

def monthly_summary(month, year):
    total = 0
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                d = datetime.datetime.strptime(row[0], "%Y-%m-%d")
                if d.month == month and d.year == year:
                    total += float(row[2])
        print(f"Total Expenses for {month}/{year}: {total}")
    except FileNotFoundError:
        print("No data yet!")

# --- Main Menu ---
while True:
    print("\n1. Add Expense")
    print("2. View All Expenses")
    print("3. Monthly Summary")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category (Food/Travel/Shopping/etc): ")
        amount = input("Enter amount: ")
        note = input("Enter note: ")
        add_expense(date, category, amount, note)
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        month = int(input("Enter month (1-12): "))
        year = int(input("Enter year (YYYY): "))
        monthly_summary(month, year)
    elif choice == "4":
        break
    else:
        print("Invalid choice, try again.")
