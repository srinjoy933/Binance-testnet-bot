# Binance Futures Testnet Trading Bot

A simplified, robust Python CLI application to place `MARKET` and `LIMIT` orders on the Binance Futures Testnet (USDT-M). This project uses direct REST API calls (`requests`) to ensure a clean, reliable, and decoupled API layer without heavy third-party SDK dependencies.

## ⚙️ Setup Instructions

**1. Clone/Unzip the project** and navigate into the `trading_bot` directory.

**2. Create a Virtual Environment (Recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate