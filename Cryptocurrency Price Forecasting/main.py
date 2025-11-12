# Cryptocurrency Price Forecasting Using Time Series Models
# Author: Your Name | BSc (Data Science) Final Year Project

from src.data_loader import load_crypto_data
from src.forecasting_model import train_arima_model, forecast_future
from src.visualization import plot_prices

def main():
    symbol = 'BTC-USD'   # You can change to 'ETH-USD' or 'DOGE-USD'
    steps = 30            # Number of future days to forecast

    # Step 1: Load data
    df = load_crypto_data(symbol)
    print(df.head())

    # Step 2: Train ARIMA model
    model_fit = train_arima_model(df['price'])

    # Step 3: Forecast
    forecast_df = forecast_future(model_fit, steps=steps, last_date=df.index[-1])

    # Step 4: Visualization
    plot_prices(df, forecast_df, symbol)

    # Step 5: Save forecast results
    forecast_df.to_csv("data/crypto_price_forecast.csv")
    print("\n✅ Forecast saved in 'data/crypto_price_forecast.csv'")
    print("🎯 Project completed successfully!")

if __name__ == "__main__":
    main()
