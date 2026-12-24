# Smart Expense Tracker Application
# Project File: expense_tracker.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
class ExpenseTracker:

    def __init__(self, file_name):
        self.file_name = file_name
        self.data = pd.DataFrame(columns=["Date", "Amount", "Category", "Description"])
        self.load_data()

    # Load and clean expense data
    def load_data(self):
        try:
            self.data = pd.read_csv(self.file_name)
            self.clean_data()
            print("Expense data loaded successfully.")
        except FileNotFoundError:
            print("CSV file not found. A new expense file will be created.")
            self.data = pd.DataFrame(columns=["Date", "Amount", "Category", "Description"])

    def clean_data(self):
        if self.data.empty:
            return

        self.data["Date"] = pd.to_datetime(self.data["Date"], errors="coerce")
        self.data["Amount"] = pd.to_numeric(self.data["Amount"], errors="coerce")

        self.data = self.data.dropna(subset=["Date", "Amount", "Category"])
        self.data = self.data[self.data["Amount"] > 0]
        self.data["Category"] = self.data["Category"].astype(str).str.strip()
        self.data["Description"] = self.data["Description"].fillna("")
        self.data = self.data.reset_index(drop=True)

    # Add a new expense with validation
    def add_expense(self, date, amount, category, description):
        valid_categories = ["Food", "Transport", "Utilities", "Entertainment"]
        date_value = pd.to_datetime(date, errors="coerce")
        if pd.isna(date_value):
            print("Invalid date. Enter date in YYYY-MM-DD format.")
            return
        try:
            amount_value = float(amount)
        except ValueError:
            print("Invalid amount. Please enter a number.")
            return
        if amount_value <= 0:
            print("Amount must be greater than zero.")
            return
        if category not in valid_categories:
            print("Invalid category. Choose a valid category.")
            return
        # Store expense in the DataFrame
        new_expense = pd.DataFrame([{
            "Date": date_value,
            "Amount": amount_value,
            "Category": category,
            "Description": description}])

        self.data = pd.concat([self.data, new_expense], ignore_index=True)
        self.data.to_csv(self.file_name, index=False, date_format="%Y-%m-%d")
        print("Expense added successfully.")

    # Display total and average expenses
    def get_summary(self):
        if self.data.empty:
            print("No expens data aveilable.")
            return
        amounts = np.array(self.data["Amount"])

        print("\n*********************Expense Summary ***********************")
        print("Total Expenses:", np.sum(amounts)) #using numpy
        print("Average Expense:", np.mean(amounts))
        print("\nCatogory-wise Total Expenses_________________:")
        print(self.data.groupby("Category")["Amount"].sum())

    # Filter expenses by category, date range, or amount
    def filter_expenses(self, condition):
        if self.data.empty:
            print("No expense data available.")
            return

        print("\n1. Filter by Category")
        print("2. Filter by Date Range")
        print("3. Filter by Amount")

        choice = input("Enter your choice: ")
        result = self.data.copy()

        if choice == "1":
            category = input("Enter category: ")
            result = result[result["Category"].str.lower() == category.lower()]

        elif choice == "2":
            start_date = pd.to_datetime(input("Enter start date (YYYY-MM-DD): "))
            end_date = pd.to_datetime(input("Enter end date (YYYY-MM-DD): "))
            result = result[(result["Date"] >= start_date) &(result["Date"] <= end_date) ]

        elif choice == "3":
            amount = float(input("Enter amount: "))
            result = result[result["Amount"] >= amount]

        else:
            print("Invalid choice.")
            return

        print("\nFiltered Expenses:")
        print(result.to_string(index=False))

    # Display a report with key metrics
    def generate_report(self):
        if self.data.empty:
            print("No expense data available.")
            return

        amounts = np.array(self.data["Amount"])

        print("\n*******************Expense Reporit ****************************")
        print("Total Expenses:", np.sum(amounts))
        print("Average Expense:", np.mean(amounts))
        print("Maximum Expense:", np.max(amounts))
        print("Minimum Expense:", np.min(amounts))

        print("\nTop Spending Category:")
        category_total = self.data.groupby("Category")["Amount"].sum()
        print(category_total.idxmax(), ":", category_total.max())

        # Monthly average spending
        monthly_total = self.data.groupby(self.data["Date"].dt.to_period("M"))["Amount"].sum()
        print("\nMonthly Average Spending:___________")
        print(monthly_total.mean())
        # Spending percentage by category
        print("\nSpending Percentage by Category:_____________")
        percentage = (category_total / category_total.sum()) * 100
        print(percentage.round(2))

    # visualizations
    def show_charts(self):
        if self.data.empty:
            print("No expense data available.")
            return

        category_total = self.data.groupby("Category")["Amount"].sum()

        #BarChart: Total expenses by category using seaborn 
        plt.figure(figsize=(8, 5))
        sns.barplot(x=category_total.index, y=category_total.values)
        plt.title("Total Expenses by Category")
        plt.xlabel("Category")
        plt.ylabel("Total Amunt")
        plt.tight_layout()
        plt.show()

        #Line Graph: Spending trends over time
        monthly_total = self.data.groupby(self.data["Date"].dt.to_period("M"))["Amount"].sum()
        #plt.figure(figsize=(8, 5))
        plt.plot(monthly_total.index.astype(str), monthly_total.values, marker="o")
        plt.title("Spending Trends Over Time")
        plt.xlabel("Month")
        plt.ylabel("Total Amount")
        plt.tight_layout()
        plt.grid()
        plt.show()

        # 3. Pie Chart: Spending distribution by category
        plt.figure(figsize=(7, 7))
        plt.pie(category_total.values,labels=category_total.index,autopct="%1.1f%%")
        plt.title("Spending Distribution by Category")
        plt.tight_layout()
        plt.show()

        # 4. Histogram: Frequency of expense amounts
        plt.figure(figsize=(8, 5))
        plt.hist(self.data["Amount"], bins=5, edgecolor="black")
        plt.title("Frequency of Expense Amounts")
        plt.xlabel("Expense Amount")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.show()


# Main program
tracker = ExpenseTracker("expenses.csv")

while True:
    print("\n============================SMART EXPENSE TRACKER ====================================")
    print("1. Add Expense")
    print("2. Show Summary")
    print("3. Filter Expenses")
    print("4. Generate Report")
    print("5. Show Charts")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        date = input("Enter date (YYYY-MM-DD): ")
        amount = input("Enter amount: ")
        print("Categories: Food, Transport, Utilities, Entertainment")
        category = input("Enter category: ")
        description = input("Enter description: ")
        tracker.add_expense(date, amount, category, description)

    elif choice == "2":
        tracker.get_summary()

    elif choice == "3":
        tracker.filter_expenses("")

    elif choice == "4":
        tracker.generate_report()

    elif choice == "5":
        tracker.show_charts()

    elif choice == "6":
        print(" :) Thank you for using Smart Expense Tracker.  <3 :)")
        break

    else:
        print("Invalid choice. Please try again.")
