"""
A text-based cash machine. Log in with a card number and PIN, then check your
balance, deposit, withdraw, or review past activity. Balances and history are
kept in accounts.json beside this file, so they survive between runs.

Try the built-in demo account: card 1234, PIN 0000.
"""
import json
from datetime import datetime
from pathlib import Path

DB = Path(__file__).parent / "accounts.json"


def load_accounts():
    if DB.exists():
        return json.loads(DB.read_text())
    # Seed a starter account so the app works on first launch
    return {"1234": {"pin": "0000", "name": "Demo User", "balance": 1000.0, "history": []}}


def save_accounts(accounts):
    DB.write_text(json.dumps(accounts, indent=2))


def record(account, action, amount):
    account["history"].append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "amount": amount,
        "balance": account["balance"],
    })


def main():
    accounts = load_accounts()
    card = input("Enter card number: ").strip()
    account = accounts.get(card)

    for attempt in range(3):
        if account and input("Enter PIN: ").strip() == account["pin"]:
            break
        print("Invalid card or PIN.")
    else:
        print("Too many failed attempts. Card blocked.")
        return

    print(f"\nWelcome, {account['name']}!")
    while True:
        print("\n1) Balance  2) Deposit  3) Withdraw  4) History  5) Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            print(f"Balance: ${account['balance']:.2f}")
        elif choice == "2":
            amount = float(input("Deposit amount: "))
            if amount <= 0:
                print("Amount must be positive.")
                continue
            account["balance"] += amount
            record(account, "deposit", amount)
            print(f"Deposited ${amount:.2f}. New balance: ${account['balance']:.2f}")
        elif choice == "3":
            amount = float(input("Withdraw amount: "))
            if amount <= 0:
                print("Amount must be positive.")
            elif amount > account["balance"]:
                print("Insufficient funds.")
            else:
                account["balance"] -= amount
                record(account, "withdraw", amount)
                print(f"Withdrew ${amount:.2f}. New balance: ${account['balance']:.2f}")
        elif choice == "4":
            for tx in account["history"] or [{"time": "-", "action": "no transactions", "amount": 0, "balance": account["balance"]}]:
                print(f"{tx['time']}  {tx['action']:>8}  ${tx['amount']:>8.2f}  balance ${tx['balance']:.2f}")
        elif choice == "5":
            save_accounts(accounts)
            print("Thank you for banking with us. 👋")
            return
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
