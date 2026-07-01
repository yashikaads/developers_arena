# Personal Expense Tracker

## About This Project
This project analyzes personal daily expenses using Python and Pandas.
It tracks spending patterns across different categories and payment 
methods
to help understand where money is being spent the most.

## Dataset
- File: data.csv
- Total Records: 50 rows
- Date Range: January 2024 to February 2024
- Columns: DATE, CATEGORY, DESCRIPTION, AMOUNT, PAYMENT_METHOD

## Features
- Load and explore expense data using Pandas
- Check first and last rows of dataset
- Clean missing values and duplicates
- Convert data types for accurate analysis
- Calculate total expenses
- Compare Cash vs Card spending
- Find most expensive purchase
- Calculate average amount spent
- Generate 3 different charts

## Charts Generated
- Bar Chart → Payment Method wise spending
- Pie Chart → Cash vs Card percentage split
- Histogram → Amount frequency distribution

## How to Run

Step 1: Install required libraries
pip install pandas matplotlib numpy

Step 2: Run the Python file
python3 main.py

Step 3: Charts will appear automatically on screen

## Project Structure
personal-expense-tracker/
├── main.py
├── data.csv
├── report.md
├── visualization.png
└── requirements.txt

## Key Findings
- Card payments are higher than Cash payments
- Most expensive single purchase was Electronics worth ₹3000
- Majority of expenses fall in lower amount range

## Tools Used
- Python 3
- Pandas
- Matplotlib
- Numpy

## Author
- Name: Yashika Rohilla
- Date: July 2026
- Internship: The Developers Arena
