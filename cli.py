import os
import argparse
from dotenv import load_dotenv
from bot.loggingconfig import setup_logger
from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.val import validate_inputs

def print_summary(args):
    print("\n" + "="*40)
    print("📝 ORDER REQUEST SUMMARY")
    print("="*40)
    print(f"Symbol:   {args.symbol.upper()}")
    print(f"Side:     {args.side.upper()}")
    print(f"Type:     {args.type.upper()}")
    print(f"Quantity: {args.quantity}")
    if args.price:
        print(f"Price:    {args.price}")
    print("-" * 40)

def print_response(response, success=True, error_msg=None):
    if success:
        print("\n ✅ ORDER PLACED SUCCESSFULLY")
        print("-" * 40)
        print(f"Order ID:     {response.get('orderId')}")
        print(f"Status:       {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price:    {response.get('avgPrice', 'N/A')}")
        print("="*40 + "\n")
    else:
        print("\n ❌ ORDER FAILED")
        print("-" * 40)
        print(f"Error Details: {error_msg}")
        print("="*40 + "\n")

def main():
    logger = setup_logger()
    logger.info("Initializing Trading Bot CLI...")
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("\n❌ ERROR: API credentials missing. Please check your .env file.\n")
        logger.error("Missing BINANCE_API_KEY or BINANCE_API_SECRET in environment variables.")
        return

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "buy", "SELL", "sell"], help="Order side: BUY or SELL")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "market", "LIMIT", "limit"], help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Amount to trade")
    parser.add_argument("--price", type=float, help="Limit price (Required if type is LIMIT)")
    
    args = parser.parse_args()

    try:
    
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)
        
        print_summary(args)
        
        client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
        order_service = OrderService(client)
        
        logger.info("Attempting to place order via OrderService...")
        response = order_service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        print_response(response, success=True)
        
    except ValueError as ve:
        logger.error(f"Validation Error: {ve}")
        print_response(None, success=False, error_msg=str(ve))
    except Exception as e:
        logger.error(f"Execution Error: {e}")
        print_response(None, success=False, error_msg=str(e))

if __name__ == "__main__":
    main()