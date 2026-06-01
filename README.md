# Binance Futures Testnet Trading Bot

## Overview

A Python-based trading bot for Binance Futures Testnet (USDT-M) that supports placing MARKET and LIMIT orders through a command-line interface.

The application demonstrates:

* Binance Futures Testnet integration
* API authentication and request signing
* Market and Limit order placement
* BUY and SELL support
* Input validation
* Structured logging
* Error handling
* Modular code architecture

---

## Project Structure

```text
binance-futures-testnet-bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Requirements

* Python 3.9+
* Binance Futures Testnet Account
* Binance Testnet API Key and Secret

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd binance-futures-testnet-bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file:

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

---

## Usage

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

---

## Features

* Supports BUY and SELL orders
* Supports MARKET and LIMIT order types
* Command-line interface using argparse
* Input validation
* Structured logging
* Exception handling
* Modular and reusable code

---

## Logging

All requests, responses, and errors are written to:

```text
logs/trading_bot.log
```

Sample logs for both MARKET and LIMIT orders are included.

---

## Assumptions

* User has an active Binance Futures Testnet account.
* User has generated valid Testnet API credentials.
* Trading is performed only on Binance Futures Testnet.
