# Binance Futures Trading Bot

A simplified Python application for placing orders on the Binance Futures Testnet (USDT-M).

## Features
- Place **MARKET** and **LIMIT** orders.
- Supports both **BUY** and **SELL** sides.
- Structured code with separate CLI and client layers.
- Detailed logging of requests, responses, and errors.
- Input validation for symbols, quantity, and price.

## Setup
1. **Clone the repository.**
2. **Install dependencies:**  
   `pip install -r requirements.txt`
3. **Configure API Keys:**  
   Create a `.env` file in the root directory and add your Binance Futures Testnet API credentials:
   ```env
   API_KEY=your_api_key_here
   API_SECRET=your_api_secret_here
   ```
   *Note: Ensure your API key is generated from the [Binance Futures Testnet](https://testnet.binancefuture.com).*

## Usage
Run the bot using the `main.py` entry point:

### Placement Examples
- **Market Order:**  
  `python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001`
- **Limit Order:**  
  `python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000`

## Project Structure
- `main.py`: Application entry point.
- `cli.py`: Argument parsing and CLI logic.
- `bot/`: Core logic package.
  - `client.py`: Binance client initialization.
  - `orders.py`: Order placement functions.
  - `validator.py`: Input validation logic.
  - `logger.py`: Logging configuration.
- `trading_bot.log`: Log file for tracking API activity.

## Author
Shubham Mishra
