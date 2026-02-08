🏧 ATM Management System (Python)
📌 Project Description

This project is a console-based ATM Management System developed using Python.
It simulates basic ATM functionalities such as PIN verification, balance checking, deposits, withdrawals with a daily limit, transaction history, and PIN change.

This project is suitable for Python beginners and helps in understanding real-world logic implementation.

🎯 Project Objectives

Simulate ATM operations using Python

Implement PIN-based authentication

Apply daily withdrawal limits

Maintain transaction history

Allow users to change ATM PIN securely

🛠 Technologies Used

Language: Python

Concepts Used:

Variables

Loops (while)

Conditional statements (if-elif-else)

Lists

String handling

User input validation

✨ Features

🔐 Secure PIN verification (3 attempts)

💰 Check account balance

➕ Deposit money

➖ Withdraw money with daily limit

📊 Transaction history tracking

🔄 Change ATM PIN

🚪 Exit option

📂 Project Structure
ATM_Project/
│
├── atm.py        # Main Python file
└── README.txt    # Project documentation

⚙ How the System Works

System initializes balance, PIN, attempts, and daily limit.

User enters ATM PIN (maximum 3 attempts).

If PIN is correct, ATM menu is displayed.

User selects an option:

Check balance

Deposit

Withdraw

Transaction history

Change PIN

Exit

System updates balance and transaction history accordingly.

Program exits when user chooses Exit.

▶ How to Run the Project

Install Python 3.x

Open terminal / command prompt

Navigate to project folder

Run the file:

python atm.py


Follow the on-screen instructions

🧪 Sample Output
Enter ATM PIN: 1234
PIN verified successfully!

--- ATM MENU ---
1. Check Balance
2. Deposit
3. Withdraw
4. Transaction History
5. Change PIN
6. Exit

🧠 Learning Outcomes

Understanding ATM workflow

Applying security concepts (PIN & attempts)

Using lists for transaction tracking

Handling real-world conditions like withdrawal limits

Improving logical thinking in Python