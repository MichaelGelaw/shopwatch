from send_email import send_email
from compare import compare
from helper import load_selection, load_prev, save_curr, fetch_all_products

def run_watch():
    # Main function to run the watch process:
    # load selections, fetch products, compare, and send alerts.
    try:
        # Load the user's selected product IDs
        selected_ids = load_selection()
        print(f"Monitoring {len(selected_ids)} product(s)...")

    except FileNotFoundError as e:
        print(e)
        return
    except ValueError as e:
        print(e)
        return

    try:
        # Load previous product data for comparison
        prev = load_prev()
        
        # Fetch current data for all selected products
        curr = fetch_all_products(selected_ids)
        
        if not curr:
            print("Error: Failed to fetch any product data")
            return

        # Compare current data with previous data to find changes
        alerts = compare(prev, curr)
        
        # Process and send alerts
        if alerts:
            print(f"\n{len(alerts)} change(s) detected:\n")
            send_email(alerts)
        else:
            print("No changes detected.")

        # Save current data for next run's comparison
        save_curr(curr)

    except Exception as e:
        print(f"Unexpected error in main process: {e}")

if __name__ == "__main__":
    run_watch()
    