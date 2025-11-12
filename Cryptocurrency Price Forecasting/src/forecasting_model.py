from statsmodels.tsa.arima.model import ARIMA
import pandas as pd

def train_arima_model(series, order=(5,1,0)):
    """
    Trains an ARIMA model on the given time series data.
    Args:
        series (pd.Series): The price series
        order (tuple): ARIMA order (p,d,q)
    Returns:
        model_fit: Trained ARIMA model
    """
    print("🔧 Training ARIMA model...")
    model = ARIMA(series, order=order)
    model_fit = model.fit()
    print("✅ Model trained successfully!\n")
    return model_fit

def forecast_future(model_fit, steps=30, last_date=None):
    """
    Forecasts future values based on the trained ARIMA model.
    Args:
        model_fit: Trained ARIMA model
        steps (int): Number of future days to forecast
        last_date (datetime): Last date in dataset
    Returns:
        pd.DataFrame: Forecasted price DataFrame
    """
    forecast = model_fit.forecast(steps=steps)
    forecast_index = pd.date_range(start=last_date, periods=steps+1, freq='D')[1:]
    forecast_df = pd.DataFrame({'Forecast': forecast}, index=forecast_index)
    return forecast_df
