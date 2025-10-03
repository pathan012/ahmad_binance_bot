# src/market_orders.py
from utils import create_client, logger

def place_market_order(symbol, side, quantity, testnet=False):
    """
    Place a market order on Binance (dummy/test mode).
    """
    try:
        client = create_client(testnet=testnet)  # returns Binance client
        logger.info(f"Placing MARKET order: {side} {quantity} {symbol}", 
                    extra={"extra_data":{"symbol":symbol,"side":side,"quantity":quantity}})
        
        # Dummy print for now
        print(f"{'[TESTNET]' if testnet else '[REAL]'} Placing MARKET order: {side} {quantity} {symbol}")
        
        # TODO: Uncomment when integrating real Binance API
        # order = client.futures_create_order(symbol=symbol, side=side, type='MARKET', quantity=quantity)
        # logger.info("Order placed", extra={"extra_data": order})
        # return order
        
        return {"status":"success","symbol":symbol,"side":side,"quantity":quantity}
        
    except Exception as e:
        logger.error("Order error", extra={"extra_data": {"error": str(e)}})
        raise

# CLI support
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Place a futures market order")
    parser.add_argument("symbol")
    parser.add_argument("side", choices=["BUY","SELL"])
    parser.add_argument("quantity", type=float)
    parser.add_argument("--testnet", action="store_true")
    args = parser.parse_args()

    place_market_order(args.symbol, args.side, args.quantity, testnet=args.testnet)
