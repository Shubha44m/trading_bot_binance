from bot.client import get_client
from bot.orders import place_market_order, place_limit_order
from bot.logger import setup_logger
from bot.validator import validate_symbol, validate_quantity, validate_price
from cli import parse_arguments

def main():
    setup_logger()
    args = parse_arguments()

    try:
        validate_symbol(args.symbol)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)
    except ValueError as e:
        print(e)
        return

    print(f"\n--- Order Request Summary ---")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.type == "LIMIT":
        print(f"Price: {args.price}")
    print(f"-----------------------------\n")

    try:
        client = get_client()
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        return

    if args.type == "MARKET":
        result = place_market_order(
            client,
            args.symbol,
            args.side,
            args.quantity
        )
    else:
        result = place_limit_order(
            client,
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    if result:
        print("✅ Order placed successfully!")
        print(f"Order ID: {result.get('orderId')}")
        print(f"Status: {result.get('status')}")
        print(f"Executed Qty: {result.get('executedQty')}")
        print(f"Avg Price: {result.get('avgPrice', 'N/A')}")
        print(f"Full Response: {result}")
    else:
        print("❌ Order failed. Check 'trading_bot.log' for details.")

if __name__ == "__main__":
    main()
