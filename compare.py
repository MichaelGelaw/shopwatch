def compare(prev, curr):
    """
    Compare previous and current product data to detect price/availability changes.
    Returns a list of alert messages.
    """
    alerts = []
    try:
        for prod_id, prod_info in curr.items():
            prev_info = prev.get(prod_id)
            if not prev_info:
                # Skip products not in previous data, meaning new selections
                continue
            
            # Check for price changes
            if prod_info["price"] != prev_info["price"]:
                alerts.append("[ALERT] Price change detected: " +
                              f"{prev_info['price']} → {prod_info['price']} " +
                              f"(Product: {prod_info['title']}, " +
                              f"{prod_info['last_checked']} )"
                             )
            
            # Check for availability changes    
            if prod_info.get("availability") != prev_info.get("availability"):
                alerts.append("[ALERT] Availability change detected: " +
                              f"{prev_info.get('availability')} → {prod_info.get('availability')} " +
                              f"(Product: {prod_info['title']}, " +
                              f"{prod_info['last_checked']} )"
                             )
    except Exception as e:
        print(f"Error comparing products: {e}")
    
    return alerts