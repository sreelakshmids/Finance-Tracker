import pandas as pd

# Load expenses
df = pd.read_csv("expenses.csv")

# Calculate monthly summary
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period("M")
monthly_summary = df.groupby("Month")["Amount"].sum()

print("Monthly Expense Summary:")
print(monthly_summary)
