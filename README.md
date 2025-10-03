# [Your Name] - Binance USDT-M Futures CLI Bot

## Features
- Market and Limit Orders (mandatory)
- Emulated OCO (monitor & cancel)
- TWAP execution
- Validation (symbol & lot size) using exchangeInfo
- Structured JSON logging to `bot.log`

## Requirements
- Python 3.9+
- pip install -r requirements.txt

## Setup
1. Clone zip / repo.
2. Create virtualenv and activate.
3. `pip install -r requirements.txt`
4. Create a `.env` in project root:
   BINANCE_API_KEY=YOUR_KEY
   BINANCE_API_SECRET=YOUR_SECRET
   BINANCE_TLD=com
   (for Testnet set testnet flag in commands)

## Usage examples (testnet recommended)
- Market:
  `python src/market_orders.py BTCUSDT BUY 0.001 --testnet`
- Limit:
  `python src/limit_orders.py BTCUSDT SELL 0.001 40000 --testnet`
- OCO:
  Use `python -c "from src.advanced.oco import place_oco_futures; place_oco_futures(None,None,'BTCUSDT','BUY',0.001, tp_price=45000, sl_price=39000, testnet=True)"`
- TWAP:
  `python -c "from src.advanced.twap import run_twap; run_twap(None,None,'BTCUSDT','BUY',0.01, slices=5, total_duration_s=60, testnet=True)"`

## Logging
- All actions go to `bot.log` (JSON lines). Useful for grading.
