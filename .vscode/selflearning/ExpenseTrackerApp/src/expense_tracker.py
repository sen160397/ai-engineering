import pandas as pd
import matplotlib.pyplot as plt
import calendar

#Read the CSV file
df = pd.read_csv(r"C:\Users\senth\Documents\ai-engineering\.vscode\selflearning\ExpenseTrackerApp\data\expense_tracker.csv")


##############################################################################################################################
### Data Exploration (Beginner)
print("%" * 150)
print("DATA EXPLORATION")
print("%" * 150)

print("\n")
#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 1: Load and inspect the dataset")
print("*" * 100)
print("\n")
#Display the first 10 rows.
print("Display the first 10 rows of the DataFrame:")
print("-" * 100)
print(df.head(10))


#Display the last 5 rows
print("-" * 100)
print("Display the last 5 rows of the DataFrame:")
print("-" * 100)
print(df.tail(5))

#Find the number of rows and columns
print("-" * 100)
print("Number of rows and columns:")
print("-" * 100)
print(df.shape)

#Display all column names
print("-" * 100)
print("Display all column names:")
print("-" * 100)
print(df.columns)

#Identify the data types
print("-" * 100)
print("Data types:")
print("-" * 100)
print(df.dtypes)

#Display the first 10 rows.
print("Display the first 10 rows of the DataFrame:")
print("-" * 100)
print(df.head(10))

print("*" * 100)
print ("\n" * 2)
#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 2: Check data quality")
print("*" * 100)
print("\n")
#Check whether any values are missing.
print("Check for missing values:")
print("-" * 100)
print(df.isnull())


#Count missing values in each column
print("-" * 100)
print("Count missing values in each column:")
print("-" * 100)
print(df.isnull().sum())

#Check for duplicate records.
print("-" * 100)
print("Check for duplicate records:")
print("-" * 100)
print(df.duplicated().sum())

#Count the number of unique expense categories
print("-" * 100)
print("Count unique expense categories:")
print("-" * 100)
print(df['Category'].nunique())
print(df["Category"].unique())

print("\n" * 2)

##############################################################################################################################
### Basic Expense Analysis (Easy)
print("%" * 150)
print("BASIC EXPENSE ANALYSIS")
print("%" * 150)

print("\n")
#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 3: Calculate total expenses")
print("*" * 100)
print("\n")
#Total spending across the entire dataset.
print("Total expenses:")
print("-" * 100)
TOTAL_ANNUAL_EXPENSES = df['Amount'].sum()
print(TOTAL_ANNUAL_EXPENSES)

NUMBER_OF_TRANSACTIONS = df.shape[0]
print(NUMBER_OF_TRANSACTIONS)
#Average expense per transaction
print("-" * 100)
print("Average expense per transaction:")
print("-" * 100)
print(df['Amount'].mean())

#Highest individual expense
print("-" * 100)
print("Highest individual expense:")
print("-" * 100)
print(df['Amount'].max())

#Lowest individual expense
print("-" * 100)
print("Lowest individual expense:")
print("-" * 100)
print(df['Amount'].min())

#Median expense
print("-" * 100)
print("Median expense:")
print("-" * 100)
print(df['Amount'].median())

print("\n")
#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 4: Identify expensive transactions")
print("*" * 100)
print("\n")
#Display expenses greater than ₹5,000.
print("Expenses greater than ₹5,000:")
print("-" * 100)
print(df[df['Amount'] > 5000])
print("-" * 100)

print("Count transactions greater than ₹10,000:")
print("-" * 100)
print(df[df['Amount'] > 10000].shape[0])

#Display expenses between ₹1,000 and ₹3,000
print("-" * 100)
print("Expenses between ₹1,000 and ₹3,000:")
print("-" * 100)
print(df[(df['Amount'] >= 1000) & (df['Amount'] <= 3000)])
print(df[(df['Amount'] >= 1000) & (df['Amount'] <= 3000)].shape[0])

print(df[df["Amount"].between(1000, 3000)])
print(df["Amount"].between(1000, 3000).sum())

#Find the five largest expenses.
print("-" * 100)
print("Find the five largest expenses.:")
print("-" * 100)
print(df.nlargest(5, 'Amount'))

##############################################################################################################################
print("\n" * 2)
### Category Analysis (Easy to Medium)
print("%" * 150)
print("CATEGORY ANALYSIS")
print("%" * 150)

print("\n")

print("*" * 100)
#                  ****************************************************************************                              #
print("Problem 5: Analyze spending by category")
print("*" * 100)
print("\n")
#Calculate total spending for each category.
print("Total expenses:")
print("-" * 100)
TOTAL_EXPENSES_BY_CATEGORY = df.groupby('Category')['Amount'].sum()
print(df.groupby('Category')['Amount'].sum())

#Find the category with the highest spending
print("-" * 100)
print("Category with the highest spending:")
print("-" * 100)

HIGHEST_SPENDING_CATEGORY = df.groupby('Category')['Amount'].sum().idxmax()
print(HIGHEST_SPENDING_CATEGORY)

#Find the category with the lowest spending
print("-" * 100)
print("Category with the lowest spending:")
print("-" * 100)
LOWEST_SPENDING_CATEGORY = df.groupby('Category')['Amount'].sum().idxmin()
print(LOWEST_SPENDING_CATEGORY)

#Count transactions in each category
print("-" * 100)
print("Count of transactions in each category:")
print("-" * 100)
print(df.groupby('Category').size())

#Calculate average transaction amount for each category
print("-" * 100)
print("Calculate average transaction amount for each category:")
print("-" * 100)
print(df.groupby('Category')['Amount'].mean())

print("\n")

#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 6: Calculate spending percentages")
print("*" * 100)
print("\n")
#Calculate each category's percentage of total expenses.
print("Calculate each category's percentage of total expenses:")
print("-" * 100)
print(df.groupby('Category')['Amount'].sum() / df['Amount'].sum() * 100 )
print("-" * 100)

#Identify categories contributing more than 20% of total spending
print("Identify categories contributing more than 20% of total spending:")
print("-" * 100)
category_percentages = df.groupby('Category')['Amount'].sum() / df['Amount'].sum() * 100
print(category_percentages[category_percentages > 20])

#Find the combined percentage spent on Food and Shopping
print("-" * 100)
print("Combined percentage spent on Food and Shopping:")
print("-" * 100)
print(df.groupby('Category')['Amount'].sum().loc[['Food', 'Shopping']].sum() / df['Amount'].sum() * 100)

##############################################################################################################################

print("\n" * 2)
### Date-Based Analysis (Medium)
print("%" * 150)
print("DATE-BASED ANALYSIS")
print("%" * 150)

print("\n")
#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 7: Monthly expense analysis")
print("*" * 100)
print("\n")
#Convert the Date column into datetime format.
print("Convert the Date column into datetime format:")
print("-" * 100)
print(pd.to_datetime(df['Date']))


#Extract the month from each date.
print("-" * 100)
print("Extract the month from each date:")
print("-" * 100)
print(pd.to_datetime(df['Date']).dt.month)
print(pd.to_datetime(df['Date']).dt.year)

#Calculate total spending for every month
print("-" * 100)
print("Total spending for every month:")
print("-" * 100)
MONTHLY_EXPENSE = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum()
print(df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum())

#Identify the month with the highest spending
print("-" * 100)
print("Month with the highest spending:")
print("-" * 100)

HIGHEST_SPENDING_MONTH = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum().idxmax()
print(HIGHEST_SPENDING_MONTH)


#Identify the month with the lowest spending.
print("-" * 100)
print("Month with the lowest spending:")
print("-" * 100)
LOWEST_SPENDING_MONTH = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum().idxmin()
print(LOWEST_SPENDING_MONTH)
#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 8: Analyze spending patterns")
print("*" * 100)
print("\n")
#Calculate average monthly spending.
print("Calculate average monthly spending:")
print("-" * 100)

AVERAGE_MONTHLY_EXPENSE = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].mean()
print(AVERAGE_MONTHLY_EXPENSE)



# Identify months where spending exceeded the monthly average

print("-" * 100)
print("Months where spending exceeded the monthly average:")
print("-" * 100)

# Calculate total spending for each month
monthly_spending = df.groupby(
    pd.to_datetime(df['Date']).dt.month
)['Amount'].sum()

monthly_avg = monthly_spending.mean()

print("Monthly Average:", monthly_avg)
print(monthly_spending[monthly_spending > monthly_avg])

#Calculate total Food expenses for each month.
print("-" * 100)
print("Calculate total Food expenses for each month:")
print("-" * 100)
print(df[df['Category'] == 'Food'].groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum())


# Find the month with the highest Shopping expenses
print("-" * 100)
print("Find the month with the highest Shopping expenses:")
print("-" * 100)
print(df[df['Category'] == 'Shopping'].groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum().idxmax())   

#Calculate the difference between the highest and lowest monthly spending
print("-" * 100)
print("Calculate the difference between the highest and lowest monthly spending:")
print("-" * 100)
highest_monthly_spending = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum().max()
lowest_monthly_spending = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum().min ()

difference1 = highest_monthly_spending - lowest_monthly_spending
print("Difference between highest and lowest monthly spending:", difference1)

##############################################################################################################################
print("\n" * 2)
### Business Analysis (Medium)
print("%" * 150)
print("BUSINESS ANALYSIS")
print("%" * 150)
#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 9: Budget analysis")
print("*" * 100)
print("\n")

#Calculate total spending for each month.
print("Calculate total spending for each month:")
print("-" * 100)
monthly_spending = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum()
#monthly_spending_new= monthly_spending.rename_index({1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'})
monthly_spending = monthly_spending.reset_index()

monthly_spending.columns = ['Month', 'Total_Spending']

print(monthly_spending)

#Identify months exceeding the budget.
print("-" * 100)
Budget = 250000
print("Months exceeding the budget.:")
print("-" * 100)
monthly_spending = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum()
#monthly_spending_new= monthly_spending.rename_index({1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'})
monthly_spending = monthly_spending.reset_index()

monthly_spending.columns = ['Month', 'Total_Spending']

print("Month Exceeding the budget of ₹250,000:")

MONTHS_EXCEEDING_BUDGET = monthly_spending[monthly_spending['Total_Spending'] > Budget]
print(MONTHS_EXCEEDING_BUDGET)

#Calculate how much each month exceeded or stayed below budget .
print("-" * 100)

print("Amount by which each month exceeded or stayed below budget:")
print("-" * 100)
monthly_spending = df.groupby(pd.to_datetime(df['Date']).dt.month)['Amount'].sum()
monthly_spending = monthly_spending.reset_index()

monthly_spending.columns = ['Month', 'Total_Spending']

monthly_spending['Exceeded_Amount'] = monthly_spending['Total_Spending'] - Budget
print(monthly_spending)

#Count the number of months that exceeded the budget.
print("-" * 100)

print("Number of months exceeding the budget:")
print(monthly_spending[monthly_spending['Total_Spending'] > Budget].shape[0])

print("-" * 100)
#Calculate the percentage of the budget used each month.
print("-" * 100)
print("Percentage of the budget used each month:")
monthly_percentage_budget_used = (monthly_spending['Total_Spending'] / Budget) * 100
monthly_spending['Percentage_Budget_Used'] = monthly_percentage_budget_used
print(monthly_spending)

#                  ****************************************************************************                              #
print("*" * 100)
print("Problem 10: Generate a financial summary")
print("*" * 100)
print("\n")

print(type(TOTAL_ANNUAL_EXPENSES))
print(type(AVERAGE_MONTHLY_EXPENSE))
print(type(HIGHEST_SPENDING_CATEGORY))
print(type(HIGHEST_SPENDING_MONTH))
print(type(LOWEST_SPENDING_CATEGORY))
print(type(LOWEST_SPENDING_MONTH))
print(type(NUMBER_OF_TRANSACTIONS))
print(type(MONTHS_EXCEEDING_BUDGET))

monthly_totals = df.groupby(
    pd.to_datetime(df['Date']).dt.month
)['Amount'].sum()

AVERAGE_MONTHLY_EXPENSE = monthly_totals.mean()

ABOVE_BUDGET = (MONTHS_EXCEEDING_BUDGET.to_string(index = False))
print("Check")


MONTHS_EXCEEDING_BUDGET1 = len(MONTHS_EXCEEDING_BUDGET)


dict1 = {
    "Total annual expenses": TOTAL_ANNUAL_EXPENSES,
    "Average monthly expenses": AVERAGE_MONTHLY_EXPENSE,
    "Highest spending month": HIGHEST_SPENDING_MONTH,
    "Lowest spending month": LOWEST_SPENDING_MONTH,
    "Highest spending category": HIGHEST_SPENDING_CATEGORY,
    "Lowest spending category": LOWEST_SPENDING_CATEGORY,
    "Number of transactions": NUMBER_OF_TRANSACTIONS,
    "Total number of month exceeding budget": MONTHS_EXCEEDING_BUDGET1,
    "months exceedng budget" : ABOVE_BUDGET
}

FinSummary = pd.DataFrame(
    list(dict1.items()),
    columns=["Metric", "Value"]
)

print(FinSummary.to_string(index=False).replace("\\n", "\n"))



plt.figure(figsize=(10, 6))

plt.bar(TOTAL_EXPENSES_BY_CATEGORY.index, TOTAL_EXPENSES_BY_CATEGORY.values)

plt.title("Total Spending by Category")
plt.xlabel("Expense Category")
plt.ylabel("Total Expenses (₹)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
###################################################################

plt.figure(figsize=(10, 6))
plt.figure(figsize=(10, 6))

plt.plot(
    MONTHLY_EXPENSE.index,
    MONTHLY_EXPENSE.values,
    marker='o'
)

plt.title("Monthly Spending Trends")
plt.xlabel("Month")
plt.ylabel("Total Expenses (₹)")

plt.xticks(
    range(1, 13),
    [calendar.month_abbr[i] for i in range(1, 13)]
)

plt.grid(True)
plt.tight_layout()

plt.show()

#############################################################

plt.figure(figsize=(9, 9))

plt.pie(
    TOTAL_EXPENSES_BY_CATEGORY.values,
    labels=TOTAL_EXPENSES_BY_CATEGORY.index,
    autopct='%1.1f%%'
)

plt.title("Category-Wise Spending Percentage")

plt.tight_layout()
plt.show()

