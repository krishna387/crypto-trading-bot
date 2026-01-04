from binance import Client
from logger import logger

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)

        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Bot initialized on Futures Testnet")

    def market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(order)
            return order
        except Exception as e:
            logger.error(e)
            raise e

    def limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            logger.info(order)
            return order
        except Exception as e:
            logger.error(e)
            raise e

    # 🔹 ADDED PART (STOP-LIMIT ORDER)
    def stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                stopPrice=stop_price,
                price=limit_price,
                quantity=quantity,
                timeInForce="GTC"
            )
            logger.info(order)
            return order
        except Exception as e:
            logger.error(e)
            raise e
