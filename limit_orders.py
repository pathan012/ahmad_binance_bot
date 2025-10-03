# src/limit_orders.py
from utils import create_client, logger

def place_limit_order(symbol, side, quantity, price, testnet=False):
    """
    Place a limit order on Binance (dummy/test mode).
    """
    try:
        client = create_client(testnet=testnet)
        logger.info(
            f"Placing LIMIT order: {side} {quantity} {symbol} at {price}",
            extra={"extra_data":{"symbol":symbol,"side":side,"quantity":quantity,"price":price}}
        )
        
        print(f"{'[TESTNET]' if testnet else '[REAL]'} Placing LIMIT order: {side} {quantity} {symbol} at {price}")
        
        return {"status":"success","symbol":symbol,"side":side,"quantity":quantity,"price":price}
        
    except Exception as e:
        logger.error("Limit order error", extra={"extra_data": {"error": str(e)}})
        raise


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Place a futures limit order")
    parser.add_argument("symbol")
    parser.add_argument("side", choices=["BUY","SELL"])
    parser.add_argument("quantity", type=float)
    parser.add_argument("price", type=float)
    parser.add_argument("--testnet", action="store_true")
    args = parser.parse_args()

    place_limit_order(args.symbol, args.side, args.quantity, args.price, testnet=args.testnet)
