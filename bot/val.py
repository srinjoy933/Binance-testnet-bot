def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):

    if not symbol or not symbol.isalnum():
        raise ValueError("Invalid symbol format. Use alphanumeric format (e.g., BTCUSDT).")
    
    valid_sides = ["BUY", "SELL"]
    if side.upper() not in valid_sides:
        raise ValueError(f"Side must be one of {valid_sides}.")
    
    valid_types = ["MARKET", "LIMIT"]
    if order_type.upper() not in valid_types:
        raise ValueError(f"Order type must be one of {valid_types}.")
    
    
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    
    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("A valid price (>0) is strictly required for LIMIT orders.")
            
    return True