def process_atm(opening_balance, transactions, withdrawal_limit):
    balance = opening_balance
    accepted = 0
    rejected = 0

    for transaction_type, amount in transactions:
        if amount <= 0:
            rejected += 1
        elif transaction_type == "DEPOSIT":
            balance += amount
            accepted += 1
        elif transaction_type == "WITHDRAW":
            if amount > withdrawal_limit or amount > balance:
                rejected += 1
            else:
                balance -= amount
                accepted += 1
        else:
            rejected += 1

    return balance, accepted, rejected


transactions = [
    ("DEPOSIT", 500),
    ("WITHDRAW", 200),
    ("WITHDRAW", 900),
    ("TRANSFER", 100),
    ("DEPOSIT", 300)
]

result = process_atm(1000, transactions, 800)

print("ATM TRANSACTION SUMMARY")
print("Final balance : Rs.", result[0])
print("Accepted      :", result[1])
print("Rejected      :", result[2])
