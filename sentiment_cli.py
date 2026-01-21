# sentiment_cli.py
from textblob import TextBlob  # [web:13]

def get_sentiment(text: str) -> str:
    blob = TextBlob(text)  # [web:13]
    polarity = blob.sentiment.polarity  # [-1.0, 1.0] [web:13]
    if polarity > 0.1:
        return f"Sentiment: positive (score={polarity:.2f})"
    elif polarity < -0.1:
        return f"Sentiment: negative (score={polarity:.2f})"
    else:
        return f"Sentiment: neutral (score={polarity:.2f})"

if __name__ == "__main__":
    print("Type a sentence (or 'quit'):\n")
    while True:
        text = input("> ").strip()
        if text.lower() in {"q", "quit", "exit"}:
            break
        if not text:
            continue
        print(get_sentiment(text))
