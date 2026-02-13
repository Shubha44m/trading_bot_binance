from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

def get_client():
    if not API_KEY or not API_SECRET:
        raise ValueError("API_KEY and API_SECRET must be set in the .env file")
    
    client = Client(API_KEY, API_SECRET, testnet=True)
    # Ensure the client is indeed targeting the futures testnet
    # For python-binance, futures methods use a different endpoint automatically
    return client
