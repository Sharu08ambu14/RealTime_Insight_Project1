import pandas as pd
from prophet import Prophet

def train_forecaster(df):
    """
    df: DataFrame with columns 'ds' (date) and 'y' (sentiment)
    """
    model = Prophet(daily_seasonality=True)
    model.fit(df)
    return model

def predict_trend(model, periods=7):
    future = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future)
    return forecast[['ds', 'yhat']].tail(periods)
