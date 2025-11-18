# ShopWatch

A web-based product monitoring application that allows you to track products from the FakeStore API and receive email alerts when prices or availability change.

## About This Project

This project was developed as part of **ITGN 130 Programming in Python** course at the **University of Dubai** for the **Fall 2025-26** semester.

## Features

-  **Product Browsing**: Browse and search through products from the FakeStore API
-  **Watchlist Management**: Add or remove products to/from your watchlist with a single click
-  **Search & Filter**: Real-time search by product name and filter by category
-  **Email Alerts**: Receive automated email notifications when product prices or availability change
-  **Price-Based Availability**: Treats any product with a positive price as "In Stock"
-  **Modern UI**: Clean, responsive interface with card-based product layout
-  **Product Ratings**: Visual star ratings for each product

## Project Structure

```
shopwatch/
├── app.py                         # Flask web application (main UI)
├── main.py                        # Scheduler that calls run_watch in a loop
├── run_watch.py                   # Single run of the monitoring pipeline
├── compare.py                     # Price/availability comparison logic
├── helper.py                      # Utility functions for data management
├── send_email.py                  # Email notification system
├── requirements.txt               # Python dependencies
├── data/
│   ├── selected.json              # User's watchlist (product IDs)
│   └── previous_results.json      # Previous product data for comparison
├── templates/
│   ├── select.html                # Main product selection page
│   └── email_alert.html           # Email template for alerts
└── static/
    ├── style.css                  # Application styles
    └── script.js                  # Client-side JavaScript
```

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Email account with SMTP access (for email alerts)

## Installation

1. **Clone or download the repository**
   ```bash
   cd shopwatch
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create a `.env` file** in the project root for email configuration:
   ```env
   # SMTP Configuration
   SMTP_HOST=localhost
   SMTP_PORT=1025
   SMTP_USER=
   SMTP_PASS=
   SMTP_USE_SSL=false
   SMTP_USE_TLS=false

   # Email Addresses
   EMAIL_SENDER=test@example.com
   EMAIL_RECEIVER=test@example.com
   ```
   See the [Email Setup](#email-setup) section below for configuration examples using MailHog or Mailtrap.

## How to Run

### 1. Start the Web Application

Run the Flask web server to access the product selection interface:

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000` (or `http://localhost:5000`).

Open your web browser and navigate to that URL to:
- Browse products
- Search and filter products
- Add products to your watchlist

### 2. Run Price Monitoring

After selecting products in the web interface, run the monitoring script to check for price/availability changes.  
For a single pass (recommended during development):

```bash
python run_watch.py
```

To run automated, repeated checks (demo loop every minute):

```bash
python main.py
```

Both scripts will:
- Load your selected products from `data/selected.json`
- Fetch current product data from the API
- Compare with previous data
- Send email alerts if changes are detected
- Save current data for the next comparison

> **Availability logic**: Products with `price > 0` are considered "In Stock"; anything else is treated as "Out of Stock".

**Tip**: You can set up a cron job (Linux/macOS) or Task Scheduler (Windows) to run `main.py` periodically (e.g., every hour or daily).

## Usage

### Adding Products to Watchlist

1. Start the Flask app: `python app.py`
2. Open `http://localhost:5000` in your browser
3. Browse or search for products
4. Click "Add to Watchlist" on any product card
5. The button will change to "Added" (orange) to confirm

### Monitoring Products

1. After adding products to your watchlist, run: `python run_watch.py` (or `python main.py` for repeated runs)
2. The script will check for price and availability changes
3. If changes are detected, you'll receive an email alert (if configured)
4. The script saves current data for future comparisons

### Email Alerts

Email alerts are sent when:
- Product price changes
- Product availability changes (in stock ↔ out of stock)

If email is not configured, alerts will be printed to the console instead.

## Configuration


### Email Setup

The application uses environment variables from a `.env` file for email configuration. For development and testing, you can use email testing services that capture emails without actually sending them:

#### MailHog

MailHog is a local email testing tool that captures emails sent by your application. It's perfect for development and testing.

**Installation:**
- **Windows**: Download from [MailHog releases](https://github.com/mailhog/MailHog/releases) or use `choco install mailhog`
- **macOS**: `brew install mailhog`
- **Linux**: Download binary from [MailHog releases](https://github.com/mailhog/MailHog/releases)

**Running MailHog:**
```bash
# Start MailHog (runs on port 1025 for SMTP and 8025 for web UI)
mailhog
```

**Configuration:**
```env
SMTP_HOST=localhost
SMTP_PORT=1025
SMTP_USER=
SMTP_PASS=
SMTP_USE_SSL=false
SMTP_USE_TLS=false
EMAIL_SENDER=test@example.com
EMAIL_RECEIVER=test@example.com
```

Access the MailHog web interface at `http://localhost:8025` to view captured emails.

#### Mailtrap

Mailtrap is a cloud-based email testing service that provides a safe environment for testing email functionality without sending real emails.

**Setup:**
1. Sign up for a free account at [mailtrap.io](https://mailtrap.io)
2. Create an inbox in your Mailtrap account
3. Copy the SMTP credentials from your inbox settings

**Configuration:**
```env
SMTP_HOST=smtp.mailtrap.io
SMTP_PORT=2525
SMTP_USER=your-mailtrap-username
SMTP_PASS=your-mailtrap-password
SMTP_USE_SSL=false
SMTP_USE_TLS=true
EMAIL_SENDER=test@example.com
EMAIL_RECEIVER=test@example.com
```

View captured emails in your Mailtrap inbox dashboard.


## Technologies Used

- **Backend**: Python 3, Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **API**: [FakeStore API](https://fakestoreapi.com/)
- **Email**: SMTP (via Python's `smtplib`)
- **Templating**: Jinja2
- **Notifications**: Toastify.js
- **Styling**: Custom CSS with Poppins font

## Data Files

- `data/selected.json`: Stores the list of product IDs in your watchlist
- `data/previous_results.json`: Stores previous product data for comparison

These files are created automatically when you use the application.

## Troubleshooting

### Email not sending
- Verify your `.env` file has correct SMTP credentials
- For Gmail, ensure you're using an App Password, not your regular password
- Check that `SMTP_USE_TLS` or `SMTP_USE_SSL` is set correctly for your provider
- Check firewall/antivirus settings that might block SMTP connections

### No products showing
- Ensure you have an active internet connection (app fetches from FakeStore API)
- Check browser console for JavaScript errors

### Watchlist not saving
- Ensure the `data/` directory exists and is writable
- Check file permissions

## License

This project is open source and available for personal use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Notes

- This application uses the FakeStore API, which provides sample product data
- For production use with real e-commerce APIs, you may need to adjust the API endpoints and data structure
- Email alerts require proper SMTP configuration

