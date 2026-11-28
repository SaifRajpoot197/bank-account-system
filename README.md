# Python ATM & Bank Account Simulator

A simple command-line banking application built in Python using Object-Oriented Programming (OOP) principles. It allows users to authenticate with a PIN, check their balance, deposit or withdraw funds, and automatically saves account updates to a JSON file.

## Features
* **PIN Authentication:** Basic security check before accessing account actions.
* **Account Management:** View account holder details and current balance.
* **Transactions:** Deposit money and withdraw funds with insufficient balance validation.
* **Data Persistence:** Automatically saves updated account balances to a `Save.json` file after every transaction.

## Prerequisites
* Python 3.x installed on your system.
* No external libraries required (uses Python's built-in `json` module).

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project directory:
   ```bash
   cd python-atm-simulator
   ```
3. Run the script:
   ```bash
   python main.py
   ```
   *(Note: Replace `main.py` with your actual Python file name if different.)*

## Usage
* **Default PIN:** `1234`
* Follow the on-screen menu prompts to withdraw (`1`), deposit (`2`), or exit (`3`).
