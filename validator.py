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


def classify_order(total):
    """Classify an order total into 'large', 'medium', or 'small'."""
    if total >= 500:
        return "large"
    elif total >= 200:
        return "medium"
    else:
        return "small"


def summarize(valid_orders):
    """Calculate paid revenue and count valid orders per status."""
    paid_revenue = 0.0
    status_counts = {}

    for order in valid_orders:
        if order["status"] == "paid":
            paid_revenue += order["total"]
        status = order["status"]
        status_counts[status] = status_counts.get(status, 0) + 1

    return (round(paid_revenue, 2), status_counts)
