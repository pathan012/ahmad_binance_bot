# twap.py -- simple TWAP: split quantity into n equal market orders
import time
from utils import create_client, validate_order_params, logger

def run_twap(api_key, api_secret, symbol, side, total_quantity, slices=5, total_duration_s=60, testnet=True):
    client = create_client(api_key, api_secret, testnet=testnet)
    params = validate_order_params(client, symbol, total_quantity)
    q_adj = params["quantity"]
    # recompute chunk size
    slice_qty = q_adj / slices
    slice_qty = round(slice_qty, 8)  # adjust precision as needed
    interval = total_duration_s / slices
    results = []
    logger.info("Starting TWAP", extra={"extra_data":{"symbol":symbol,"total_qty":q_adj,"slices":slices,"interval":interval}})
    for i in range(slices):
        try:
            logger.info(f"TWAP slice {i+1}/{slices}", extra={"extra_data": {"qty":slice_qty}})
            order = client.futures_create_order(symbol=symbol, side=side, type='MARKET', quantity=slice_qty)
            logger.info("TWAP slice executed", extra={"extra_data": order})
            results.append(order)
        except Exception as e:
            logger.error("TWAP slice error", extra={"extra_data": {"error":str(e)}})
        time.sleep(interval)
    logger.info("TWAP complete")
    return results
