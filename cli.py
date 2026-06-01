import argparse
from bot.orders import OrderManager


def print_order_summary(symbol, side, order_type, quantity, price):
    print("\n========== ORDER REQUEST SUMMARY ==========")
    print(f"Symbol     : {symbol}")
    print(f"Side       : {side}")
    print(f"Order Type : {order_type}")
    print(f"Quantity   : {quantity}")

    if order_type == "LIMIT":
        print(f"Price      : {price}")

    print("==========================================\n")


def print_order_response(response):
    print("\n========== ORDER RESPONSE ==========")
    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Average Price : {response.get('avgPrice')}")
    print("====================================")
    print("\nOrder placed successfully.\n")


def main():
    parser = argparse.ArgumentParser(
        description="Simplified Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", required=False, type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    symbol = args.symbol.upper()
    side = args.side.upper()
    order_type = args.type.upper()
    quantity = args.quantity
    price = args.price

    try:
        print_order_summary(symbol, side, order_type, quantity, price)

        manager = OrderManager()
        response = manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print_order_response(response)

    except Exception as error:
        print("\nOrder failed.")
        print(f"Reason: {error}")
        print("Check logs/trading_bot.log for more details.\n")


if __name__ == "__main__":
    main()