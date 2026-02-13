from binance.exceptions import BinanceAPIException
import logging

def place_market_order(client, symbol, side, quantity):
    try:
        logging.info(f"Placing MARKET {side} order for {symbol} - Qty: {quantity}")
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logging.info(f"MARKET ORDER SUCCESS: {order}")
        return order
    except BinanceAPIException as e:
        logging.error(f"MARKET ORDER FAILED: {e.status_code} - {e.message}")
        return None


def place_limit_order(client, symbol, side, quantity, price):
    try:
        logging.info(f"Placing LIMIT {side} order for {symbol} - Qty: {quantity} at Price: {price}")
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logging.info(f"LIMIT ORDER SUCCESS: {order}")
        return order
    except BinanceAPIException as e:
        logging.error(f"LIMIT ORDER FAILED: {e.status_code} - {e.message}")
        return None
