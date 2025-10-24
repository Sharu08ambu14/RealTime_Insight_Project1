from textblob import TextBlob

def analyze_sentiment(text):
    if not text.strip():
        return 0
    blob = TextBlob(text)
    return blob.sentiment.polarity  # -1 to 1
