import requests, json, os
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables from .env file
load_dotenv()

# File paths for storing data
DATA_FILE = "data/previous_results.json"
SELECTION_FILE = "data/selected.json"

def load_selection():
    # Load the list of selected product IDs from the selection file.
    if not os.path.exists(SELECTION_FILE):
        raise FileNotFoundError("selected.json not found! Please select products first.")
    with open(SELECTION_FILE) as f:
        try:
            data = json.load(f)
            if not data:
                raise ValueError("No products selected! Please select products first.")
        except json.JSONDecodeError:
            raise ValueError("selected.json is corrutpted or empty! Please re-select products.")
        return data  # list of ids as strings 

def load_prev():
    # Load the previous product data. Returns empty dict if file doesn't exist.
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE) as f:
        return json.load(f)

def save_curr(data):
    # Save the current product data to disk for future comparisons.
    # If a product failed to fetch, preserve its previous data.
    selected_ids = load_selection()
    prev = load_prev()
    merged_data = data.copy()  # Start with successfully fetched products
    
    # For any selected ID that failed to fetch, preserve previous data
    for pid in selected_ids:
        if pid not in merged_data and pid in prev:
            merged_data[pid] = prev[pid]
            print(f"Preserving previous data for product ID {pid} (fetch failed)")
    
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(merged_data, f, indent=2)
    print(f"Successfully saved {len(merged_data)} products to {DATA_FILE}")
 

def fetch_product(pid):
    # Fetch product data from the FakeStore API by product ID.
    url = f"https://fakestoreapi.com/products/{pid}"
    try:
        r = requests.get(url, timeout=8)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print(f"Error fetching product {pid}: {e}")
        return None
    
def fetch_all_products(selected_ids):
    # Fetch product data for all selected IDs and return a dict of current product info.
    curr = {}
    
    for pid in selected_ids:
        data = fetch_product(pid)
        if not data:
            print(f"Error: Skipping product ID {pid} due to fetch error.")
            continue
        
        try:
            curr[str(data["id"])] = {
                "title": data.get("title", "N/A"),
                "price": data.get("price"),
                "availability": "In Stock" if (data.get("price") or 0) > 0 else "Out of Stock",
                "last_checked": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
        except KeyError as e:
            print(f"Warning: Missing expected field {e} in product data")
            continue
    
    return curr


    