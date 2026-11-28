records = [
    ("TX101", 2500),
    ("TX102", 15000),
    ("TX101", 700),
    ("TX103", 4200),
    ("TX104", 12000)
]

seen_ids = set()
suspicious = []

for transaction_id, amount in records:
    reasons = []

    if transaction_id in seen_ids:
        reasons.append("Duplicate ID")
    else:
        seen_ids.add(transaction_id)

    if amount > 10000:
        reasons.append("High value")

    if len(reasons) > 0:
        suspicious.append(
            (transaction_id, amount, ", ".join(reasons))
        )

print("SUSPICIOUS TRANSACTION REPORT")

for item in suspicious:
    print(item[0], "| Rs.", item[1], "|", item[2])
