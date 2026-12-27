from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(text):
    if not isinstance(text, str) or not text.strip() or len(text) > 4000:
        raise ValueError('Review must contain 1 to 4000 characters.')
    score = analyzer.polarity_scores(text)['compound']
    sentiment = 'positive' if score >= 0.05 else 'negative' if score <= -0.05 else 'neutral'
    return {'sentiment': sentiment, 'score': score}
