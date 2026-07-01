# DAY:1-2 LOAD CSV FILE
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

print("Day 1-2: Load CSV file")

df=pd.read_csv("expenses.csv",sep='\t')
print(df)
print(df.shape)

# DAY:3 DATA EXPLORATION
print("Day 3: Data Exploration")

print("THE FIRST ROWS OF CSV FILE")
print(df.head()) # to print first 4 rows of csv file

print("THE LAST ROWS OF CSV FILE")
print(df.tail()) # to print last 4 rows of csv file

print("NAME OF THE COLUMNS")
print(df.columns) # to print the name of column from csv file

print("THE TYPE OF DATA TYPE IS")
print(df.dtypes)    # to print the type of data type

print("CLEAN THE DATA")

print("1) CHECK FOR MISSING VALUES")
print(df.isnull().sum()) # to check the missing values

print("2) TO DROP THE MISSING VALUES ")
print(df.dropna()) # to drop the missing values

print("3) TO REMOVE THE DUPLICATES")
print(df.drop_duplicates()) # to remove the duplicates

print("4) CONVERTING THE DATA TYPES ")
df=df.astype({"AMOUNT":"float"}) # to converting the data types
print(df)

# DAY : 4 ANALYZE DATA
# METTRIC 1: TOTAL EXPENSE

print("METRIC 1: TOTAL EXPENSE")
Total_expense=df["AMOUNT"].sum()
print("Total_expense")

#METRIC 2: CASH VS CARD

print("CASH VS CARD")
payment_split=df.groupby("PAYMENT_METHOD")["AMOUNT"].sum()
print(payment_split)

#METRIC 3: MOST EXPENSIVE PURCHASE

print("MOST EXPENSIVE PURCHASE")
most_expensive=df.loc[df["AMOUNT"].idxmax()]
print(most_expensive)

#METRIC 4: AVERAGE AMOUNT

print("AVERAGE AMOUNT")
average_amount=df["AMOUNT"].sum()
print(average_amount)


# DAY 5: CREATE CHARTS

print("CREATE CHARTS")

#1} BARCHART FOR PAYMENT METHOD
print("BARCHART")
plt.bar(payment_split.index, payment_split.values, color=["#dd7692","#18d5f1"])
plt.title("Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Amount")
plt.show()

#2} PIE CHART FOR AVERAGE AMOUNT
print("PIE CHART")
plt.pie(payment_split.values, labels=payment_split.index, autopct='%1.1f%%',colors=["#4c4ed4","#c1dd33"])
plt.title("Payment Method")
plt.show()

#3} HISTOGRAM FOR AMOUNT
print("HISTOGRAM")
plt.hist(df["AMOUNT"], bins=5, edgecolor="black", color=["#BD35C2"])
plt.title("Amount")
plt.xlabel("Amount")
plt.ylabel("Frequency")
plt.show()

