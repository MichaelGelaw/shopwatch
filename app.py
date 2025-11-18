from flask import Flask, render_template, request
import requests, json, os

app = Flask(__name__)
SELECTION_FILE = "data/selected.json"

def load_selected():
    if os.path.exists(SELECTION_FILE):
        try:
            with open(SELECTION_FILE) as f:
                return json.load(f)
        except:
            return []
    return []

def write_watchlist(ids):
    with open(SELECTION_FILE, "w") as f:
        json.dump(ids, f)

@app.route('/')
def home():
    # Fetch all products from Fake Store API
    products = requests.get("https://fakestoreapi.com/products").json()

    # load previously selected IDs
    selected_ids = load_selected()

    return render_template("select.html",
                           products=products,
                           selected_ids=selected_ids)

@app.route("/update_watchlist", methods=["POST"])
def update_watchlist():
    data = request.get_json()
    product_id = str(data["product_id"])
    
    ids = load_selected()
    if product_id in ids:
        ids.remove(product_id)
    else:
        ids.append(product_id)

    write_watchlist(ids)
     # JS informs the user of success using a toast notification
    return ('', 204)

if __name__ == '__main__':
    app.run(debug=True)
