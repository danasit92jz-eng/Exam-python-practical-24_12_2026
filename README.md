# Exam-python-practical-24_12_2026
# Smart Expense Tracker Application

## 1. Project Overview
The **Smart Expense Tracker Application** is a Python-based project designed to help users recorde, manage, monitor, and analyze their daily expenses.
This application allows users to add expenses, view expense summaries, filter expense records, generate financial reports, and visualize spending patterns using differente charts.
The project uses Python programming concepts such as Control Structuress, Object-Oriented Programming (OOP), NumPy, Pandas, Matplotlib, and Seaborn.
## 2. Project Objectives
- To record dailly expenses with date, amount, category, and description.
- To validate user input and prevent invalid expense entries.
- To calculate totale and average expenses.
- To filter expenses based on category, date range, and amount.
- To analyze expenses using NumPy and Pandas.
- To generate expense reports with important financial metrics.
- To visualize spending patterns using different charts.
## 3. Technologies and Libraries Used
 Technology 
  Python ->Main programming language 
  Pandas 
  NumPy 
  Matplotlib 
  Seaborn
  CSV 
## 4. Project Features
### 1. Add Expense
- Accepts expense date, amount, category, and description.
- Validates date format.
- Checks whether the amount is a valid positive number.
- Validates the expense category.
- Stores new expenses in the CSV dataset.
### 2. Show Expense Summary
- Calculates total expenses.
- Calculates average expenses.
- Displays category-wise total expenses.
- Uses NumPy for numerical calculations.
### 3. Filter Expenses
Users can filter expense records using:
- Category
- Date Range
- Amount
Pandas is used to filter and display the required expensse records.
### 4. Generate Expense Report
The application generates a report containing:
- Total Expenses
- Average Expense
- Maximum Expense
- Minimum Expense
- Top Spending Category
- Monthly Average Spending
- Spending Percentage by Category
### 5. Data Visualization
The application generates four different charts:
**Bar Chart**
- Displays total expenses by category.
- Created using Seaborn.
**Line Graph**
- Displays monthly spending trends over time.
- Created using Matplotlib.
**Pie Chart**
- Displays proportional spending distribution by category.
- Showss the percentage of expenses in each category.
**Histogram**
- Displays the frequency distribution of expense amounts.
## 5. OOP Class and Methods
The project contains an `ExpenseTracker` class.
has method load_data(),clean_data(),add_expenses(),get_summary(),filter_expenses(),generate_report(),show_charts()
## 6. Dataset Details
The project uses a CSV file named `expenses.csv`.
The dataset contains the following columns:
Data
Amount
Category
Description

### Expense Categories
- Food
- Transport
- Utilities
- Entertainment
## 7. Project Folder Structure
```text
Exam-python-practical-24_12_2026/
|-expense_tracker.py
│
|- expenses.csv
│- README.md
```
## 8. Installation and Setup
### Step 1: Install Python
Install Python on your computer.
### Step 2: Install Required Libraries
Open Command Prompt and execute:
```bash
pip install pandas numpy matplotlib seaborn
```
### Step 3: Download Project Files
Download the following files:
- `expense_tracker.py`
- `expenses.csv`
------>>>>Keep both files in the same folder.
### Step 4: Run the Application
Open `expense_tracker.py` in Python IDLE and press **F5** to execute the program.
## 9. Application Menu
When the program runs, the following menu is displayed:
```text
===============================
      SMART EXPENSE TRACKER
===============================

1. Add Expense
2. Show Summary
3. Filter Expenses
4. Generate Report
5. Show Charts
6. Exit

Enter your choice:
```
Select the required option to perform the operation.
## 10. Python Concepts Covered
This project demonstrates the following concepts: 
1. Control Structures
2. Arrays
3. Object-Oriented Programming
4. NumPy
5. Pandas
6. Matplotlib
7. Seaborn
8. File Handling
9. Input Validation

## 11. Expected Output
The application provides:
- Successful expense entry.
- Expense summary with total and average.
- Filtered expense records.
- Financial report with key metrics.
- Four graphical representations of expense data.
## 12. Conclusion
The Smart Expense Tracker Application provides a simple way to manage and analyze daily expenses.
Through this project, we learn how to combine Python programming, Object-Oriented Programming, NumPy, Pandas, and data visualization libraries to develop a practical data analysis application.
---
**Project Name:** Smart Expense Tracker Application
**Main Python File:** `expense_tracker.py`
**Dataset File:** `expenses.csv`
****Language:** Python
**Authour:** Dipali Savaliya
# Output:
<img width="1662" height="827" alt="image" src="https://github.com/user-attachments/assets/6b510456-b786-453d-8455-c8ca26ab40a8" />
<img width="572" height="455" alt="image" src="https://github.com/user-attachments/assets/a3d107c8-eb12-4b0a-b028-fdfb1b47328b" />
<img width="1457" height="930" alt="image" src="https://github.com/user-attachments/assets/7bde7239-799f-4f44-a9cd-5cd5a04e0da6" />
<img width="1107" height="192" alt="image" src="https://github.com/user-attachments/assets/8796d95e-e73d-4fe2-b04a-c40ab184e532" />
<img width="800" height="500" alt="Figure_1" src="https://github.com/user-attachments/assets/3da849a5-9ad3-47d3-b2a5-fc45ccfd1b75" />
<img width="640" height="480" alt="Figure_2" src="https://github.com/user-attachments/assets/da9628ac-ddcb-41f2-ae7e-5844b1a10331" />
<img width="700" height="700" alt="Figure_3" src="https://github.com/user-attachments/assets/0c646232-982d-4226-8bd7-a6fe46c144bd" />
<img width="800" height="500" alt="Figure_4" src="https://github.com/user-attachments/assets/82fe320b-3386-41b4-be0a-30f4bc06b0db" />


