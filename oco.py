# oco.py -- emulate OCO for futures by placing TP & SL algos and monitoring
import time
from utils import create_client, validate_order_params, logger

def place_oco_futures(api_key, api_secret, symbol, side, quantity, tp_price, sl_price, sl_stop_price=None, testnet=True, poll_interval=2):
    """
    Emulate OCO:
    1) Place a Take-Profit (LIMIT) order (opposite side).
    2) Place a Stop (STOP_MARKET or STOP) order (opposite side).
    3) Poll orders: once one is filled, cancel the other.
    """
    client = create_client(api_key, api_secret, testnet=testnet)
    # validate
    params = validate_order_params(client, symbol, quantity)
    q = params["quantity"]

    # side mapping: if we BUY base to open long, TP/SL are SELL
    exit_side = "SELL" if side.upper() == "BUY" else "BUY"
    try:
        logger.info("Placing TP order", extra={"extra_data": {"symbol":symbol,"tp":tp_price}})
        tp_order = client.futures_create_order(
            symbol=symbol, side=exit_side, type='LIMIT', timeInForce='GTC', quantity=q, price=str(tp_price)
        )
        logger.info("TP placed", extra={"extra_data": tp_order})

        # For stop, use STOP_MARKET if you want market when triggered (safer)
        stop_order_type = 'STOP_MARKET'
        stop_params = {"symbol":symbol, "side":exit_side, "type":stop_order_type, "stopPrice": str(sl_price), "quantity": q}
        if sl_stop_price:
            stop_params["stopPrice"] = str(sl_stop_price)

        logger.info("Placing SL order", extra={"extra_data": {"stop_params": stop_params}})
        sl_order = client.futures_create_order(**stop_params)
        logger.info("SL placed", extra={"extra_data": sl_order})

        tp_id = tp_order.get("orderId")
        sl_id = sl_order.get("orderId")

        # Poll loop
        logger.info("Starting OCO monitor", extra={"extra_data": {"tp_id":tp_id, "sl_id":sl_id}})
        while True:
            tp_status = client.futures_get_order(symbol=symbol, orderId=tp_id)
            sl_status = client.futures_get_order(symbol=symbol, orderId=sl_id)
            # statuses contain 'status' field: NEW, PARTIALLY_FILLED, FILLED, CANCELED
            if tp_status.get("status") == "FILLED":
                logger.info("TP filled, cancelling SL", extra={"extra_data": tp_status})
                client.futures_cancel_order(symbol=symbol, orderId=sl_id)
                break
            if sl_status.get("status") == "FILLED":
                logger.info("SL filled, cancelling TP", extra={"extra_data": sl_status})
                client.futures_cancel_order(symbol=symbol, orderId=tp_id)
                break
            time.sleep(poll_interval)

        logger.info("OCO finished")
    except Exception as e:
        logger.error("OCO error", extra={"extra_data": {"error":str(e)}})
        raise
