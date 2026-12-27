# Stock Portfolio Tracker

## About the Project

Stock Portfolio Tracker is a Python-based application that helps users manage their stock investments. It allows users to purchase stocks, sell shares, view their portfolio, and calculate investment performance.

The application stores portfolio information in a CSV file so that the data remains available when the program is restarted.

## Key Features

- Purchase stocks from the available stock list.
- Sell owned shares.
- View stock holdings and investment details.
- Calculate total invested amount.
- Display current portfolio value.
- Calculate profit or loss.
- Save portfolio details automatically.
- Load previously saved portfolio information.
- Validate user inputs.

## Technologies Used

- Python 3
- CSV Module
- OS Module

## Python Concepts Implemented

- Functions
- Dictionaries and Lists
- Loops
- Conditional Statements
- File Handling
- Exception Handling
- CSV Data Processing
- Mathematical Calculations

## Available Stock Symbols

The application uses predefined sample market prices for:

- AAPL
- TSLA
- MSFT
- GOOGL
- AMZN

Note: The stock prices are sample values and are not connected to a live stock market API.

## Project Structure

Task2_StockPortfolioTracker/

- stock_portfolio.py
- portfolio_data.csv
- README.md

## Installation and Execution

Step 1: Install Python 3.

Step 2: Download the project files.

Step 3: Open the project folder in Visual Studio Code.

Step 4: Open the terminal.

Step 5: Run the following command:

```text
python stock_portfolio.py
```

## Application Menu

1. Purchase Stock
2. View Investments
3. Sell Stock
4. Save Portfolio
5. Exit

## How to Use

1. Run the Python program.
2. Select an option from the menu.
3. Enter the stock symbol and required details to purchase shares.
4. View your investments to check portfolio performance.
5. Select the sell option to update your holdings.
6. Save your portfolio details.
7. Exit the application.

## Data Storage

Portfolio information is stored in `portfolio_data.csv`. The program reads the saved information when it starts and updates the file whenever a purchase or sale is recorded.

## Author

Sidhartha Balasani

## Project Status

Completed – Local execution and basic functionality tested.