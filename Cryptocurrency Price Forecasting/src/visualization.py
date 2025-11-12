import matplotlib.pyplot as plt

def plot_prices(df, forecast_df, symbol='BTC-USD'):
    """
    Plots historical and forecasted cryptocurrency prices.
    """
    plt.figure(figsize=(10,5))
    plt.plot(df['price'], label='Historical Price', color='blue')
    plt.plot(forecast_df['Forecast'], label='Forecasted Price', color='red')
    plt.title(f'{symbol} Price Forecast')
    plt.xlabel('Date')
    plt.ylabel('Price (USD)')
    plt.legend()
    plt.show()
