import datetime


# ==========================
# Colors
# ==========================

CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"


# ==========================
# Data
# ==========================

expenses = []
last_deleted_expense = None
budget = 0


# ==========================
# Add Expense
# ==========================

def add_expense():
    title = input("Enter expense title: ").strip()

    if not title:
        print(RED + "Title cannot be empty!" + RESET)
        return

    try:
        amount = int(input("Enter expense amount: "))

        if amount <= 0:
            print(RED + "Amount must be greater than 0!" + RESET)
            return

    except ValueError:
        print(RED + "Invalid amount!" + RESET)
        return

    category = input("Enter category: ").strip()

    if not category:
        print(RED + "Category cannot be empty!" + RESET)
        return

    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)

    if budget > 0:
        total = 0

        for item in expenses:
            total += item["amount"]

        if total > budget:
            print(
                RED
                + "Warning: You have exceeded your budget!"
                + RESET
            )

    save_to_file(False)

    print(GREEN + "Expense added successfully!" + RESET)


# ==========================
# Show Expenses
# ==========================

def show_expenses():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    for expense in expenses:
        print("Title:", expense["title"])
        print(f"Amount: {expense['amount']:,}")
        print("Category:", expense["category"])
        print("Date:", expense["date"])
        print("-------------------------")


# ==========================
# Search Expense
# ==========================

def search_expense():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    search_term = input("Enter to search: ").strip()

    if not search_term:
        print(RED + "Search cannot be empty!" + RESET)
        return

    found = False
    result_count = 0

    for expense in expenses:
        if (
            search_term.lower() in expense["title"].lower()
            or search_term.lower() in expense["category"].lower()
        ):
            found = True
            result_count += 1

            print("Title:", expense["title"])
            print(f"Amount: {expense['amount']:,}")
            print("Category:", expense["category"])
            print("Date:", expense["date"])
            print("-------------------------")

    if found:
        print(GREEN + f"{result_count} expense(s) found." + RESET)
    else:
        print(RED + "Expense not found!" + RESET)


# ==========================
# Delete Expense
# ==========================

def delete_expense():
    global last_deleted_expense

    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    delete_term = input("Enter expense title to delete: ").strip()

    if not delete_term:
        print(RED + "Title cannot be empty!" + RESET)
        return

    matches = []

    for expense in expenses:
        if delete_term.lower() in expense["title"].lower():
            matches.append(expense)

    if not matches:
        print(RED + "Expense not found!" + RESET)
        return

    for index, expense in enumerate(matches, start=1):
        print(
            f"{index}. {expense['title']} | "
            f"{expense['amount']:,} | "
            f"{expense['category']}"
        )

    try:
        choice = int(input("Choose expense to delete: "))
    except ValueError:
        print(RED + "Invalid choice!" + RESET)
        return

    if choice < 1 or choice > len(matches):
        print(RED + "Invalid choice!" + RESET)
        return

    selected_expense = matches[choice - 1]

    confirm = input(
        f"Are you sure you want to delete "
        f"'{selected_expense['title']}'? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print(YELLOW + "Delete cancelled." + RESET)
        return


    last_deleted_expense = selected_expense
    expenses.remove(selected_expense)

    save_to_file(False)

    print(
        GREEN
        + f"Expense '{selected_expense['title']}' deleted successfully!"
        + RESET
    )


# ==========================
# Edit Expense
# ==========================

def edit_expense():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    edit_term = input("Enter expense title to edit: ").strip()

    if not edit_term:
        print(RED + "Title cannot be empty!" + RESET)
        return

    matches = []

    for expense in expenses:
        if edit_term.lower() in expense["title"].lower():
            matches.append(expense)

    if not matches:
        print(RED + "Expense not found!" + RESET)
        return

    for index, expense in enumerate(matches, start=1):
        print(
            f"{index}. {expense['title']} | "
            f"{expense['amount']:,} | "
            f"{expense['category']}"
        )

    try:
        choice = int(input("Choose expense to edit: "))
    except ValueError:
        print(RED + "Invalid choice!" + RESET)
        return

    if choice < 1 or choice > len(matches):
        print(RED + "Invalid choice!" + RESET)
        return

    selected_expense = matches[choice - 1]

    print("Current title:", selected_expense["title"])
    print("Current amount:", selected_expense["amount"])
    print("Current category:", selected_expense["category"])

    new_title = input("Enter new title: ").strip()

    if not new_title:
        print(RED + "Title cannot be empty!" + RESET)
        return

    try:
        new_amount = int(input("Enter new amount: "))

        if new_amount <= 0:
            print(RED + "Amount must be greater than 0!" + RESET)
            return
        
    except ValueError:
        print(RED + "Invalid amount!" + RESET)
        return
    
    new_category = input("Enter new category: ").strip()

    if not new_category:
        print(RED + "Category cannot be empty!" + RESET)
        return
    
    selected_expense["title"] = new_title
    selected_expense["amount"] = new_amount
    selected_expense["category"] = new_category

    save_to_file(False)

    print(GREEN + "Expense updated successfully!" + RESET)

# ==========================
# Show Total Expenses
# ==========================

def show_total_expenses():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(GREEN + f"Total Expenses: {total:,}" + RESET)


# ==========================
# Save Expenses
# ==========================

def save_to_file(show_message=True):
    with open("expenses.txt", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['title']} | "
                f"{expense['amount']} | "
                f"{expense['category']} | "
                f"{expense['date']}\n"
            )

    if show_message:
        print(GREEN + "Expenses saved successfully!" + RESET)


# ==========================
# Load Expenses
# ==========================

def load_from_file():
    expenses.clear()

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split(" | ")

                if len(parts) != 4:
                    continue

                try:
                    amount = int(parts[1])

                    if amount <= 0:
                        continue

                except ValueError:
                    continue

                if not parts[0].strip() or not parts[2].strip():
                    continue

                try:
                    datetime.datetime.strptime(
                        parts[3],
                        "%Y-%m-%d %H:%M:%S"
                    )
                except ValueError:
                    continue

                expense = {
                    "title": parts[0],
                    "amount": amount,
                    "category": parts[2],
                    "date": parts[3]
                }

                expenses.append(expense)

    except FileNotFoundError:
        pass


# ==========================
# Clear All Expenses
# ==========================

def clear_expenses():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    confirm = input(
        "Are you sure you want to delete ALL expenses? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print(YELLOW + "Clear cancelled." + RESET)
        return

    expenses.clear()

    save_to_file(False)

    print(GREEN + "All expenses cleared successfully!" + RESET)


# ==========================
# Category Summary
# ==========================

def category_summary():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    categories = []

    for expense in expenses:
        category = expense["category"]

        if category not in categories:
            categories.append(category)

    for category in categories:
        total = 0

        for expense in expenses:
            if expense["category"] == category:
                total += expense["amount"]

        print(f"{category}: {total:,}")


# ==========================
# Highest Expense
# ==========================

def highest_expense():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    print("Highest Expense:")
    print("Title:", highest["title"])
    print(f"Amount: {highest['amount']:,}")
    print("Category:", highest["category"])
    print("Date:", highest["date"])


# ==========================
# Lowest Expense
# ==========================

def lowest_expense():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    lowest = expenses[0]

    for expense in expenses:
        if expense["amount"] < lowest["amount"]:
            lowest = expense

    print("Lowest Expense:")
    print("Title:", lowest["title"])
    print(f"Amount: {lowest['amount']:,}")
    print("Category:", lowest["category"])
    print("Date:", lowest["date"])


# ==========================
# Average Expense
# ==========================

def average_expense():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    average = total / len(expenses)

    print(GREEN + f"Average Expense: {average:,.2f}" + RESET)


# ==========================
# Filter by Category
# ==========================

def filter_by_category():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    category = input("Enter category: ").strip()

    if not category:
        print(RED + "Category cannot be empty!" + RESET)
        return

    found = False

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            found = True

            print("Title:", expense["title"])
            print(f"Amount: {expense['amount']:,}")
            print("Category:", expense["category"])
            print("Date:", expense["date"])
            print("-------------------------")

    if not found:
        print(RED + "No expenses found in this category!" + RESET)


# ==========================
# Filter by Date
# ==========================

def filter_by_date():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    date = input("Enter date (YYYY-MM-DD): ").strip()

    if not date:
        print(RED + "Date cannot be empty!" + RESET)
        return

    try:
        datetime.datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print(RED + "Invalid date format!" + RESET)
        return

    found = False

    for expense in expenses:
        if expense["date"].startswith(date):
            found = True

            print("Title:", expense["title"])
            print(f"Amount: {expense['amount']:,}")
            print("Category:", expense["category"])
            print("Date:", expense["date"])
            print("-------------------------")

    if not found:
        print(RED + "No expenses found on this date!" + RESET)


# ==========================
# Set Budget
# ==========================

def set_budget():
    global budget

    try:
        new_budget = int(input("Enter your budget: "))

        if new_budget <= 0:
            print(
                RED
                + "Budget must be greater than 0!"
                + RESET
            )
            return

    except ValueError:
        print(RED + "Invalid budget!" + RESET)
        return

    budget = new_budget

    with open("budget.txt", "w") as file:
        file.write(str(budget))

    print(GREEN + f"Budget set to {budget:,}" + RESET)


# ==========================
# Load Budget
# ==========================

def load_budget():
    global budget

    try:
        with open("budget.txt", "r") as file:
            budget = int(file.read())

    except (FileNotFoundError, ValueError):
        budget = 0


# ==========================
# Budget Status
# ==========================

def budget_status():
    if budget == 0:
        print(YELLOW + "No budget has been set!" + RESET)
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    remaining = budget - total

    print(f"Budget: {budget:,}")
    print(f"Total Expenses: {total:,}")

    if remaining >= 0:
        print(GREEN + f"Remaining Budget: {remaining:,}" + RESET)
    else:
        print(RED + f"Budget Exceeded: {abs(remaining):,}" + RESET)


# ==========================
# Statistics Summary
# ==========================

def statistics_summary():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    total = 0
    highest = expenses[0]
    lowest = expenses[0]

    for expense in expenses:
        total += expense["amount"]

        if expense["amount"] > highest["amount"]:
            highest = expense

        if expense["amount"] < lowest["amount"]:
            lowest = expense

    average = total / len(expenses)

    print(CYAN + "===== Statistics Summary =====" + RESET)
    print(f"Number of Expenses: {len(expenses)}")
    print(f"Total Expenses: {total:,}")
    print(f"Average Expense: {average:,.2f}")
    print(f"Highest Expense: {highest['amount']:,}")
    print(f"Lowest Expense: {lowest['amount']:,}")

# ==========================
# sort expenses
# ==========================

def sort_expenses():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    print("1. Lowest to Highest")
    print("2. Highest to Lowest")

    choice = input("Choose sorting option: ").strip()
    if choice == "1":
        sorted_expenses = sorted(
        expenses,
        key=lambda expense: expense["amount"]
    )

    elif choice == "2":
        sorted_expenses = sorted(
        expenses,
        key=lambda expense: expense["amount"],
        reverse=True
    )

    else:
        print(RED + "Invalid choice!" + RESET)
        return
    
    for expense in sorted_expenses:
        print("Title:", expense["title"])
        print(f"Amount: {expense['amount']:,}")
        print("Category:", expense["category"])
        print("Date:", expense["date"])
        print("-------------------------")

# ==========================
# monthly summary
# ==========================

def monthly_summary():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    month = input("Enter month (YYYY-MM): ").strip()

    if not month:
        print(RED + "Month cannot be empty!" + RESET)
        return
    try:
         datetime.datetime.strptime(month, "%Y-%m")
    except ValueError:
        print(RED + "Invalid month format! Use YYYY-MM." + RESET)
        return

    monthly_expenses = []

    for expense in expenses:  
        if expense["date"].startswith(month):
            monthly_expenses.append(expense)

    if not monthly_expenses:
        print(RED + "No expenses found for this month!" + RESET)
        return    

    total = 0

    for expense in monthly_expenses:
        total += expense["amount"]

    average = total / len(monthly_expenses)

    highest = monthly_expenses[0]
    lowest = monthly_expenses[0]

    for expense in monthly_expenses:
        if expense["amount"] > highest ["amount"]:
            highest = expense

        if expense["amount"] < lowest ["amount"]:   
            lowest = expense
     
    print(CYAN + "===== Monthly Summary =====" + RESET)
    print(f"Month: {month}")
    print(f"Number of Expenses: {len(monthly_expenses)}")
    print(f"Total Expenses: {total:,}")
    print(f"Average Expense: {average:,.2f}")
    print(f"Highest Expense: {highest['amount']:,}")
    print(f"Lowest Expense: {lowest['amount']:,}")

# ==========================
# expense trend
# ==========================

def expense_trend():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    dates = []

    for expense in expenses:
        date = expense["date"][:10]

        if date not  in dates:    
            dates.append(date)

    print(CYAN + "===== Expense Trend =====" + RESET)

    for date in dates:
        total = 0

        for expense in expenses:
            if expense["date"].startswith(date):
                total += expense["amount"]

        print(f"{date}: {total:,}")

# ==========================
# export report
# ==========================

def export_report():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    with open("expense_report.txt", "w") as file:
        file.write("===== Expense Report =====\n\n")

        for expense in expenses:
            file.write(f"Title: {expense['title']}\n")
            file.write(f"Amount: {expense['amount']:,}\n")
            file.write(f"Category: {expense['category']}\n")
            file.write(f"Date: {expense['date']}\n")
            file.write("-------------------------\n")

        total = 0

        for expense in expenses:
            total += expense["amount"]

        file.write(f"Total Expenses: {total:,}\n") 

    print(GREEN + "Report exported successfully!" + RESET)          

# ==========================
# check password
# ==========================

def check_password():
    password = input("Enter password: ")

    with open("password.txt", "r") as file:
        saved_password = file.read()

    if password == saved_password:
        print(GREEN + "Access granted!" + RESET)
        return True

    print(RED + "Wrong password!" + RESET)
    return False

# ==========================
#  change_password
# ==========================

def change_password():
    current_password = input("Enter current password: ")

    try:
        with open("password.txt", "r") as file:
            saved_password = file.read()

    except FileNotFoundError:
        print(RED + "Password file not found!" + RESET)
        return

    if current_password != saved_password:
        print(RED + "Wrong password!" + RESET)
        return

    new_password = input("Enter new password: ")

    if not new_password:
        print(RED + "Password cannot be empty!" + RESET)
        return

    confirm_password = input("Confirm new password: ")

    if new_password != confirm_password:
        print(RED + "Passwords do not match!" + RESET)
        return

    with open("password.txt", "w") as file:
        file.write(new_password)

    print(GREEN + "Password changed successfully!" + RESET)   

# ==========================
# backup data
# ==========================

def backup_data():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    with open("expenses.txt", "r") as file:
        data = file.read()

    with open("expenses_backup.txt", "w") as backup_file:    
        backup_file.write(data)

    print(GREEN + "Backup created successfully!" + RESET)

# ==========================
# Restore 
# ==========================

def restore_backup():

    try:
        with open("expenses_backup.txt", "r") as file:
            data = file.read()

    except FileNotFoundError:
        print("Backup file not found!")
        return   

    with open("expenses.txt", "w") as file:
        file.write(data)

    load_from_file()

    print(GREEN + "Backup restored successfully!" + RESET)

# ==========================
# Category Budget
# ==========================

def category_budget():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    category = input("Enter category: ").strip()

    if not category:
        print(RED + "Category cannot be empty!" + RESET)
        return

    try:
        budget = float(input("Enter budget: "))

        if budget <= 0:
            print(RED + "Budget must be greater than 0!" + RESET)
            return

    except ValueError:
        print(RED + "Invalid budget!" + RESET)
        return

    spent = 0

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            spent += expense["amount"]

    remaining = budget - spent

    print(CYAN + "===== Category Budget =====" + RESET)
    print("Category:", category)
    print(f"Budget: {budget:,.2f}")
    print(f"Spent: {spent:,.2f}")
    print(f"Remaining: {remaining:,.2f}")

    if remaining < 0:
        print(RED + "Budget exceeded!" + RESET)

# ==========================
# Undo Last Delete
# ==========================

def undo_last_delete():
    global last_deleted_expense

    if last_deleted_expense is None:
        print(RED + "No deleted expense to undo!" + RESET)
        return

    expenses.append(last_deleted_expense)
    save_to_file(False)

    last_deleted_expense = None

    print(
        GREEN
        + "Last deleted expense restored successfully!"
        + RESET
    )

    

# ==========================
# Date Range filter
# ==========================

def date_range_filter():
    if not expenses:
        print("No expenses found!")
        return

    start_date = input("Enter start date (YYYY-MM-DD): ")
    end_date = input("Enter end date (YYYY-MM-DD): ")

    try:
        start_date = datetime.datetime.strptime(start_date, "%Y-%m-%d")
        end_date = datetime.datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format! Please use YYYY-MM-DD.")
        return

        
    end_date = end_date.replace(hour=23, minute=59, second=59)

    print(CYAN + "===== Date Range Filter =====" + RESET)

    found = False

    for expense in expenses:
        expense_date = datetime.datetime.strptime(
            expense["date"], "%Y-%m-%d %H:%M:%S"
        )

        if start_date <= expense_date <= end_date:
            print("Title:", expense["title"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("Date:", expense["date"])
            print("-------------------------")

            found = True

    if not found:
        print("No expenses found in this date range!")

# ==========================
# Overall Budget
# ==========================

def overall_budget():
    if not expenses:
        print(RED + "No expenses found!" + RESET)
        return

    try:
        budget = float(input("Enter overall budget: "))

        if budget <= 0:
            print(RED + "Budget must be greater than 0!" + RESET)
            return

    except ValueError:
        print(RED + "Invalid budget!" + RESET)
        return

    spent = 0

    for expense in expenses:
        spent += expense["amount"]

    remaining = budget - spent

    print(CYAN + "===== Overall Budget =====" + RESET)
    print(f"Budget: {budget:,.2f}")
    print(f"Spent: {spent:,.2f}")
    print(f"Remaining: {remaining:,.2f}")

    if remaining < 0:
        print(RED + "Budget exceeded!" + RESET)

# ==========================
# Show Menu
# ==========================

def show_menu():
    print(CYAN + "===== Expense Tracker Pro =====" + RESET)
    print(YELLOW + "1. Add Expense" + RESET)
    print(YELLOW + "2. Show Expenses" + RESET)
    print(YELLOW + "3. Search Expense" + RESET)
    print(YELLOW + "4. Delete Expense" + RESET)
    print(YELLOW + "5. Edit Expense" + RESET)
    print(YELLOW + "6. Show Total Expenses" + RESET)
    print(YELLOW + "7. Save to File" + RESET)
    print(YELLOW + "8. Load from File" + RESET)
    print(YELLOW + "9. Exit" + RESET)
    print(YELLOW + "10. Clear All Expenses" + RESET)
    print(YELLOW + "11. Category Summary" + RESET)
    print(YELLOW + "12. Highest Expense" + RESET)
    print(YELLOW + "13. Lowest Expense" + RESET)
    print(YELLOW + "14. Average Expense" + RESET)
    print(YELLOW + "15. Filter by Category" + RESET)
    print(YELLOW + "16. Filter by Date" + RESET)
    print(YELLOW + "17. Set Budget" + RESET)
    print(YELLOW + "18. Budget Status" + RESET)
    print(YELLOW + "19. Statistics Summary" + RESET)
    print(YELLOW + "20. Sort Expenses" + RESET)
    print(YELLOW + "21. Monthly Summary" + RESET)
    print(YELLOW + "22. Expense Trend" + RESET)
    print(YELLOW + "23. Export Report" + RESET)
    print(YELLOW + "24. Change Password" + RESET)
    print(YELLOW + "25. Backup Data" + RESET)
    print(YELLOW + "26. Restore Backup" + RESET)
    print(YELLOW + "27. Category Budget" + RESET)
    print(YELLOW + "28. Undo Last Delete" + RESET)
    print(YELLOW + "29. Date Range Filter" + RESET)
    print(YELLOW + "30. Overall Budget" + RESET) 

# ==========================
# Main Program
# ==========================

if not check_password():
    print(RED + "Access denied!" + RESET)
    exit()


load_budget()
load_from_file()

while True:
    show_menu()

    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        search_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        edit_expense()

    elif choice == "6":
        show_total_expenses()

    elif choice == "7":
        save_to_file()

    elif choice == "8":
        load_from_file()

    elif choice == "9":
        print("Exit")
        break

    elif choice == "10":
        clear_expenses()

    elif choice == "11":
        category_summary()

    elif choice == "12":
        highest_expense()

    elif choice == "13":
        lowest_expense()

    elif choice == "14":
        average_expense()

    elif choice == "15":
        filter_by_category()

    elif choice == "16":
        filter_by_date()

    elif choice == "17":
        set_budget()

    elif choice == "18":
        budget_status()

    elif choice == "19":
        statistics_summary()

    elif choice == "20":
        sort_expenses()  

    elif choice == "21":
        monthly_summary() 

    elif choice == "22":
        expense_trend()         

    elif choice == "23":
        export_report()

    elif choice == "24":
        change_password() 

    elif choice == "25":
        backup_data()   

    elif choice == "26":
        restore_backup() 

    elif choice == "27":
        category_budget()  

    elif choice == "28":
        undo_last_delete()  

    elif choice == "29":
        date_range_filter()

    elif choice == "30":
         overall_budget()               

    else:
        print(RED + "Invalid option!" + RESET)


