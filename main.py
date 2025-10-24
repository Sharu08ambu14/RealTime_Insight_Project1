# main.py

from modules.news_collector import fetch_news
from modules.sentiment_engine import analyze_sentiment
from modules.alert_system import send_alert
import pandas as pd
import json
from datetime import datetime
from sklearn.linear_model import LinearRegression
from apscheduler.schedulers.blocking import BlockingScheduler

def run_job():
    print(f"Job started at {datetime.now()}")

    # Step 1: Fetch news
    articles = fetch_news()
    if not articles:
        print("No news fetched.")
        return

    # Step 2: Sentiment analysis
    sentiments = []
    dates = []
    for article in articles:
        title = article.get("title") or ""
        description = article.get("description") or ""
        text = title + " " + description
        score = analyze_sentiment(text)
        sentiments.append(score)
        dates.append(datetime.now())

    if not sentiments:
        print("No sentiment scores calculated.")
        return

    avg_sentiment = sum(sentiments) / len(sentiments)
    print("Average Sentiment Score:", avg_sentiment)

    # Step 3: Forecast using LinearRegression
    forecast_serializable = []
    try:
        df = pd.DataFrame({
            'day_index': range(len(sentiments)),
            'sentiment_score': sentiments
        })
        model = LinearRegression().fit(df[['day_index']], df['sentiment_score'])

        future_days = pd.DataFrame({'day_index': range(len(sentiments), len(sentiments)+7)})
        predicted = model.predict(future_days)

        # Prepare forecast dict
        forecast_serializable = []
        for i, val in enumerate(predicted):
            future_date = datetime.now() + pd.Timedelta(days=i+1)
            forecast_serializable.append({
                'ds': future_date.strftime("%Y-%m-%d %H:%M:%S"),
                'yhat': float(val)
            })

        print("Predicted next 7 days sentiment:", forecast_serializable)

    except Exception as e:
        print("Forecasting failed:", e)
        forecast_serializable = []

    # Step 4: Alerts
    if avg_sentiment > 0.2:
        send_alert(f"📈 Positive market sentiment detected! Avg Score: {avg_sentiment:.2f}")
    elif avg_sentiment < -0.2:
        send_alert(f"⚠️ Negative market sentiment detected! Avg Score: {avg_sentiment:.2f}")
    else:
        send_alert(f"😐 Neutral market sentiment. Avg Score: {avg_sentiment:.2f}")

    # Step 5: Save summary
    summary = {
        "average_sentiment": avg_sentiment,
        "forecast_next_7_days": forecast_serializable
    }

    with open("latest_summary.json", "w") as f:
        json.dump(summary, f, indent=4)

    print(f"Job finished at {datetime.now()}\n")


# Scheduler
scheduler = BlockingScheduler()
scheduler.add_job(run_job, 'interval', minutes=5)  # every 5 minutes

# Run immediately first time
run_job()

print("Scheduler started. Press Ctrl+C to exit.")
scheduler.start()
