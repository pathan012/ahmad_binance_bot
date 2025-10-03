# src/cli.py
from market_orders import place_market_order
from limit_orders import place_limit_order
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich import box

console = Console()
order_history = []

def show_order_history():
    if not order_history:
        console.print(Panel("[bold yellow]No orders placed yet[/bold yellow]", style="dim"))
        return
    
    table = Table(title="Order History", box=box.ROUNDED, show_lines=True)
    table.add_column("Type", justify="center")
    table.add_column("Symbol", justify="center")
    table.add_column("Side", justify="center")
    table.add_column("Qty", justify="center")
    table.add_column("Price", justify="center")
    table.add_column("Testnet", justify="center")
    
    for o in order_history:
        table.add_row(
            o.get("type","-"),
            o.get("symbol","-"),
            o.get("side","-"),
            str(o.get("quantity","-")),
            str(o.get("price","-")),
            str(o.get("testnet","-"))
        )
    console.print(table)

def main():
    console.clear()
    console.rule("[bold cyan]Ahmad Binance Bot CLI[/bold cyan]", style="cyan")
    
    while True:
        # Main menu
        menu = Table(title="Main Menu", box=box.DOUBLE_EDGE)
        menu.add_column("Option", justify="center")
        menu.add_column("Description", justify="left")
        menu.add_row("1", "Market Order")
        menu.add_row("2", "Limit Order")
        menu.add_row("3", "Show Order History")
        menu.add_row("0", "Exit")
        console.print(menu)
        
        choice = Prompt.ask("Enter option", choices=["1","2","3","0"])
        
        if choice == "0":
            console.print("[bold red]Exiting...[/bold red]")
            break
        
        elif choice == "3":
            show_order_history()
            continue
        
        # Common inputs
        symbol = Prompt.ask("Enter Symbol (e.g. BTCUSDT)").upper()
        side = Prompt.ask("Enter Side", choices=["BUY","SELL"]).upper()
        quantity = float(Prompt.ask("Enter Quantity", default="0.01"))
        testnet = Confirm.ask("Use Testnet?", default=True)
        
        if choice == "1":
            # Market Order
            place_market_order(symbol, side, quantity, testnet=testnet)
            order_history.append({
                "type": "MARKET",
                "symbol": symbol,
                "side": side,
                "quantity": quantity,
                "price": "-",
                "testnet": testnet
            })
        
        elif choice == "2":
            price = float(Prompt.ask("Enter Price"))
            place_limit_order(symbol, side, quantity, price, testnet=testnet)
            order_history.append({
                "type": "LIMIT",
                "symbol": symbol,
                "side": side,
                "quantity": quantity,
                "price": price,
                "testnet": testnet
            })
        
        console.print("[bold green]✅ Order processed successfully![/bold green]\n")
        if not Confirm.ask("Place another order?", default=True):
            break

if __name__ == "__main__":
    main()
