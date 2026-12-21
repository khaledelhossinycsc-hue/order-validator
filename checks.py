"""Self-checks comparing validator functions against hand-worked expectations."""

import validator

# (a) Hand calculation: quantity 2 * price 150.0 = 300.0
result_a = validator.validate_order(
    {"order_id": "T01", "quantity": "2", "price": "150.0", "status": "paid"}
)
print(result_a["total"] == 300.0)

# (b) Hand calculation: 500 >= 500 -> 'large'
print(validator.classify_order(500) == "large")

# (c) Hand calculation: 200 <= 499.99 < 500 -> 'medium'
print(validator.classify_order(499.99) == "medium")

# (d) Hand calculation: quantity '0' <= 0 must raise ValueError
try:
    validator.validate_order(
        {"order_id": "T02", "quantity": "0", "price": "50.0", "status": "paid"}
    )
    print(False)
except ValueError:
    print(True)

# (e) Hand calculation: empty list gives 0.0 revenue and {} status counts
print(validator.summarize([]) == (0.0, {}))
