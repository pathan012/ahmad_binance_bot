#!/bin/bash

# 1️⃣ Virtual environment check & create if missing
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# 2️⃣ Activate virtual environment
source venv/bin/activate

# 3️⃣ Install requirements
if [ -f "requirements.txt" ]; then
    echo "Installing requirements..."
    pip install -r requirements.txt
fi

# 4️⃣ Interactive inputs
read -p "Enter command (market/limit): " COMMAND
read -p "Enter symbol (e.g., BTCUSDT): " SYMBOL
read -p "Enter side (BUY/SELL): " SIDE
read -p "Enter quantity: " QUANTITY

if [ "$COMMAND" == "limit" ]; then
    read -p "Enter price: " PRICE
fi

read -p "Use testnet? (yes/no): " TESTNET_ANSWER
if [ "$TESTNET_ANSWER" == "yes" ]; then
    TESTNET="--testnet"
else
    TESTNET=""
fi

# 5️⃣ Run the bot with provided inputs
if [ "$COMMAND" == "market" ]; then
    python3 cli.py market $SYMBOL $SIDE $QUANTITY $TESTNET
elif [ "$COMMAND" == "limit" ]; then
    python3 cli.py limit $SYMBOL $SIDE $QUANTITY $PRICE $TESTNET
else
    echo "Unknown command: $COMMAND"
fi

# 6️⃣ Deactivate environment (optional)
deactivate
