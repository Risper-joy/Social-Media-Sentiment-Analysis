import nltk
from nltk.corpus import stopwords
import re

def clean_tweet(text):
    # Remove URLs, mentions, and special characters
    text = re.sub(r'http\S+|@\S+|#\S+|[^a-zA-Z\s]', '', text)
    tokens = text.lower().split()
    # Remove Stopwords
    stop_words = set(stopwords.words('english'))
    filtered_text = [w for w in tokens if not w in stop_words]
    return " ".join(filtered_text)

print(clean_tweet("I dont support GBV"))
