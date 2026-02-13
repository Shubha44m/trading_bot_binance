def validate_symbol(symbol):
    if not symbol.endswith("USDT"):
        raise ValueError("❌ Only USDT trading pairs allowed (e.g., BTCUSDT)")


def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("❌ Quantity must be greater than 0")


def validate_price(price, order_type):
    if order_type == "LIMIT" and (price is None or price <= 0):
        raise ValueError("❌ Valid price required for LIMIT order")
