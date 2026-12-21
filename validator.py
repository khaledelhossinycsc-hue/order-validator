"""Order validation, classification, and summary functions."""

ALLOWED_STATUSES = {"paid", "pending", "shipped", "cancelled"}


def validate_order(order):
    """Validate and clean a single raw order dictionary."""
    quantity = int(order["quantity"])
    price = float(order["price"])
    status = str(order["status"]).strip().lower()

    if quantity <= 0:
        raise ValueError(f"Invalid quantity: {quantity} (must be greater than 0)")

    if price <= 0:
        raise ValueError(f"Invalid price: {price} (must be greater than 0)")

    if status not in ALLOWED_STATUSES:
        raise ValueError(f"Invalid status: '{status}'")

    return {
        "order_id": order["order_id"],
        "quantity": quantity,
        "price": price,
        "status": status,
        "total": round(quantity * price, 2),
    }
