import yfinance as yf
import pandas as pd

def load_crypto_data(symbol='BTC-USD', start='2020-01-01', end='2025-11-01'):
    """
    Fetches cryptocurrency data using Yahoo Finance API.
    Args:
        symbol (str): Crypto ticker symbol (e.g., 'BTC-USD')
        start (str): Start date for historical data
        end (str): End date for historical data
    Returns:
        pd.DataFrame: DataFrame containing historical close prices
    """
    print(f"📈 Fetching data for {symbol}...")
    data = yf.download(symbol, start=start, end=end)
    df = data[['Close']].copy()
    df.dropna(inplace=True)
    df.columns = ['price']
    print("✅ Data fetched successfully!\n")
    return df
