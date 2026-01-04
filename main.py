from bot import BasicBot
from config import API_KEY, API_SECRET

# -------- COLORS --------
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

bot = BasicBot(API_KEY, API_SECRET)

def banner():
    print("=" * 60)
    print("        BINANCE FUTURES TESTNET TRADING BOT")
    print("=" * 60)

def menu():
    print("\nChoose an option:")
    print("[1] Market Order")
    print("[2] Limit Order")
    print("[3] Stop-Limit Order")
    print("[4] View Order History")
    print("[0] Exit")

# -------- INPUT VALIDATION --------
def get_symbol():
    symbol = input("Symbol (BTCUSDT): ").upper()
    if not symbol:
        raise ValueError("Symbol cannot be empty")
    return symbol

def get_side():
    side = input("Side (BUY/SELL): ").upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side

def get_quantity():
    qty = float(input("Quantity: "))
    if qty <= 0:
        raise ValueError("Quantity must be positive")
    return qty

# -------- ORDER SUMMARY --------
def confirm_order(summary):
    print(YELLOW + "\nOrder Summary" + RESET)
    print("-" * 30)
    for k, v in summary.items():
        print(f"{k:<10}: {v}")
    confirm = input("\nConfirm order? (yes/no): ").lower()
    return confirm == "yes"

# -------- ORDER HISTORY --------
def show_history():
    try:
        with open("bot.log", "r") as f:
            lines = f.readlines()[-5:]
            print(YELLOW + "\nLast 5 Orders / Logs" + RESET)
            print("-" * 50)
            for line in lines:
                print(line.strip())
    except FileNotFoundError:
        print(RED + "No log file found." + RESET)

# -------- MAIN LOOP --------
while True:
    banner()
    menu()
    choice = input("\nYour choice: ")

    try:
        if choice == "1":
            print("\n--- MARKET ORDER ---")
            symbol = get_symbol()
            side = get_side()
            qty = get_quantity()

            summary = {
                "Type": "MARKET",
                "Symbol": symbol,
                "Side": side,
                "Quantity": qty
            }

            if not confirm_order(summary):
                print(YELLOW + "Order cancelled." + RESET)
                continue

            order = bot.market_order(symbol, side, qty)
            print(GREEN + "\nMarket Order Executed Successfully" + RESET)
            print("Order ID:", order["orderId"])
            print("Status:", order["status"])

        elif choice == "2":
            print("\n--- LIMIT ORDER ---")
            symbol = get_symbol()
            side = get_side()
            qty = get_quantity()
            price = float(input("Limit Price: "))

            summary = {
                "Type": "LIMIT",
                "Symbol": symbol,
                "Side": side,
                "Quantity": qty,
                "Price": price
            }

            if not confirm_order(summary):
                print(YELLOW + "Order cancelled." + RESET)
                continue

            order = bot.limit_order(symbol, side, qty, price)
            print(GREEN + "\nLimit Order Placed Successfully" + RESET)
            print("Order ID:", order["orderId"])
            print("Status:", order["status"])

        elif choice == "3":
            print("\n--- STOP-LIMIT ORDER ---")
            symbol = get_symbol()
            side = get_side()
            qty = get_quantity()
            stop_price = float(input("Stop Price: "))
            limit_price = float(input("Limit Price: "))

            summary = {
                "Type": "STOP-LIMIT",
                "Symbol": symbol,
                "Side": side,
                "Quantity": qty,
                "Stop Price": stop_price,
                "Limit Price": limit_price
            }

            if not confirm_order(summary):
                print(YELLOW + "Order cancelled." + RESET)
                continue

            order = bot.stop_limit_order(
                symbol, side, qty, stop_price, limit_price
            )
            print(GREEN + "\nStop-Limit Order Placed Successfully" + RESET)
            print("Order ID:", order["orderId"])
            print("Status:", order["status"])

        elif choice == "4":
            show_history()

        elif choice == "0":
            print(GREEN + "\nExiting Trading Bot. Goodbye 👋" + RESET)
            break

        else:
            print(RED + "Invalid choice. Try again." + RESET)

    except Exception as e:
        print(RED + f"\nError: {e}" + RESET)
