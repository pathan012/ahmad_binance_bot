# utils.py -- client, logging, validation helpers
import os
import json
import time
import logging
from logging.handlers import RotatingFileHandler
from dotenv import load_dotenv
from decimal import Decimal, ROUND_DOWN

from binance.client import Client

load_dotenv()

LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "bot.log")

def setup_logger(name="bot", level=logging.INFO):
    logger = logging.getLogger(name)
    logger.setLevel(level)
    if not logger.handlers:
        fh = RotatingFileHandler(LOG_FILE, maxBytes=5_000_000, backupCount=3)
        fh.setLevel(level)
        fh.setFormatter(JSONFormatter())
        logger.addHandler(fh)
        sh = logging.StreamHandler()
        sh.setFormatter(JSONFormatter())
        logger.addHandler(sh)
    return logger

class JSONFormatter(logging.Formatter):
    def formatTime(self, record, datefmt=None):
        return time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(record.created))
    def format(self, record):
        base = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "module": record.module,
            "message": record.getMessage()
        }
        # include extra if provided
        if hasattr(record, "extra_data"):
            base["data"] = record.extra_data
        return json.dumps(base)

logger = setup_logger()

def create_client(api_key=None, api_secret=None, testnet=True, tld=None):
    api_key = api_key or os.getenv("BINANCE_API_KEY")
    api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
    tld = tld or os.getenv("BINANCE_TLD")  # 'com' or 'us'
    client = Client(api_key, api_secret, tld=(tld or 'com'), testnet=testnet)
    return client


# --- validation helpers ---
def get_symbol_info_futures(client, symbol):
    info = client.futures_exchange_info()
    for s in info.get("symbols", []):
        if s["symbol"] == symbol:
            return s
    raise ValueError(f"Symbol {symbol} not found in futures exchange info")

def quantize_step(quantity, step_size):
    """Round quantity down to match stepSize filter."""
    q = Decimal(str(quantity))
    step = Decimal(str(step_size))
    # number of decimals
    precision = max(0, -step.as_tuple().exponent)
    q2 = (q // step) * step
    q2 = q2.quantize(step, rounding=ROUND_DOWN)
    return float(q2)

def validate_order_params(client, symbol, quantity, price=None):
    """Validate symbol exists and quantity respects filters."""
    sym_info = get_symbol_info_futures(client, symbol)
    # find LOT_SIZE or MARKET_LOT_SIZE filter
    filters = {f['filterType']: f for f in sym_info.get('filters', [])}
    lot = filters.get('LOT_SIZE') or filters.get('MARKET_LOT_SIZE') or {}
    min_qty = float(lot.get('minQty', 0))
    step = float(lot.get('stepSize', 1))
    q_adj = quantize_step(quantity, step)
    if q_adj < min_qty or q_adj <= 0:
        raise ValueError(f"Quantity {quantity} invalid. Adjusted {q_adj}, minQty={min_qty}, step={step}")
    # price validation (optional)
    if price is not None:
        priceFilter = filters.get('PRICE_FILTER')
        if priceFilter:
            minPrice = float(priceFilter.get('minPrice', 0))
            maxPrice = float(priceFilter.get('maxPrice', 1e12))
            if not (minPrice <= float(price) <= maxPrice):
                raise ValueError(f"Price {price} out of range [{minPrice}, {maxPrice}]")
    return {"symbol_info": sym_info, "quantity": q_adj}
