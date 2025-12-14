# Crypto Dashboard

This project is a Python desktop application for monitoring cryptocurrency prices in real time using Binance public APIs.
It was created as a learning project to practice UI development, API usage, and real-time data handling.

---

## Project Description

The Crypto Dashboard shows live market data for popular cryptocurrencies such as BTC, ETH, BNB, SOL, and XRP.
It combines historical price data with real-time updates and displays them in an interactive desktop interface.

The main goal of this project is to understand:
- How to build a desktop UI with Python
- How to use REST APIs and WebSocket APIs
- How to update UI components with real-time data
- How to organize code into clear modules

---

## Main Features

- Candlestick price chart
- EMA (20) indicator
- Real-time price updates
- 24-hour price change and volume
- Recent trades (Buy / Sell)
- Asset switching from tabs
- Loading screen while data is being fetched

---

## Project Structure

```
.
├── app.py                     # Application entry point
├── requirements.txt           # Python dependencies
│
├── controller/
│   └── market_controller.py   # Main logic controller
│
├── data/
│   ├── binance_rest.py        # REST API for historical data
│   └── binance_ws.py          # WebSocket for real-time data
│
└── ui/
    ├── dashboard.py           # Main window layout
    ├── chart.py               # Price chart (candlestick + EMA)
    ├── header.py              # Top header
    ├── loading_overlay.py     # Loading screen
    └── widgets/
        ├── top_widget.py      # Market summary widget
        └── recent_trade_widget.py  # Recent trades list
```

---

## How the Application Works

1. The program starts from `app.py`
2. The dashboard UI is created
3. Historical price data is loaded using Binance REST API
4. Real-time updates are received using Binance WebSocket
5. The controller updates the UI components continuously

---

## Installation

### Requirements
- Python 3.10 or newer

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Program

```bash
python app.py
```

After running, the application will automatically connect to Binance and start showing live data.

---

## Notes

- This project uses Binance public APIs (no API key required)
- Internet connection is required
- This project is for learning and educational purposes only

---

## Possible Improvements

- Add more timeframes (1m, 5m, 15m)
- Add more technical indicators
- Improve UI performance
- Save data locally for analysis

---

## Author

Student project for learning Python, UI development, and real-time data handling.