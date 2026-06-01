from bot.client import BinanceFuturesClient
from bot.validators import validate_order_inputs


class OrderManager:
    def __init__(self):
        self.client = BinanceFuturesClient()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        symbol, side, order_type = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        return self.client._send_signed_request(
            method="POST",
            endpoint="/fapi/v1/order",
            params=params
        )