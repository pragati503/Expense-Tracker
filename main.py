import pandas as pd
import os
import matplotlib.pyplot as plt

print("Expense Tracker Started")

amount = int(input("Enter amount: "))
category = input("Enter category: ")
description = input("Enter description: ")

expense_data = {
    "Amount": [amount],
    "Category": [category],
    "Description": [description]
}

df = pd.DataFrame(expense_data)

if os.path.exists("expenses.csv"):
    df.to_csv("expenses.csv", mode='a', header=False, index=False)
else:
    df.to_csv("expenses.csv", index=False)

print("\nExpense Saved Successfully!")

print("\nAll Expenses:\n")

all_expenses = pd.read_csv("expenses.csv")

print(all_expenses)

total = all_expenses["Amount"].sum()

print("\nTotal Expense =", total)

category_summary = all_expenses.groupby("Category")["Amount"].sum()

print("\nCategory-wise Expense:\n")

print(category_summary)

# Pie Chart
category_summary.plot(kind='pie', autopct='%1.1f%%')

plt.title("Expense Distribution")

plt.ylabel("")

plt.show()

# Bar Graph
category_summary.plot(kind='bar')

plt.title("Category-wise Expense")

plt.xlabel("Category")

plt.ylabel("Amount")

plt.show()