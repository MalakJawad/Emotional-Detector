import string
from collections import Counter

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

import nltk
from nltk.corpus import stopwords
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize


nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('vader_lexicon')


with open('read.txt', encoding='utf-8') as file:
    text = file.read()

lower_case = text.lower()
cleaned_text = lower_case.translate(str.maketrans('', '', string.punctuation))


tokenized_words = word_tokenize(cleaned_text)


stop_words = set(stopwords.words('english'))
final_words = [word for word in tokenized_words if word not in stop_words]


lemmatizer = WordNetLemmatizer()
lemma_words = [lemmatizer.lemmatize(word) for word in final_words]


emotion_list = []

with open('emotions.txt', 'r', encoding='utf-8') as file:
    for line in file:
        clear_line = (
            line.replace("\n", "")
                .replace(",", "")
                .replace("'", "")
                .strip()
        )

        if ":" in clear_line:
            word, emotion = clear_line.split(":")
            emotion = emotion.strip()  # FIX leading spaces

            if word in lemma_words:
                emotion_list.append(emotion)

emotion_counter = Counter(emotion_list)

print("Detected emotions list:")
print(emotion_list)

print("\nEmotion frequency:")
print(emotion_counter)


def sentiment_analyse(sentiment_text):
    score = SentimentIntensityAnalyzer().polarity_scores(sentiment_text)

    if score['neg'] > score['pos']:
        print("\nOverall Sentiment: Negative")
    elif score['pos'] > score['neg']:
        print("\nOverall Sentiment: Positive")
    else:
        print("\nOverall Sentiment: Neutral")

sentiment_analyse(cleaned_text)


plt.figure(figsize=(9, 5))
plt.bar(emotion_counter.keys(), emotion_counter.values())
plt.xlabel("Emotions")
plt.ylabel("Frequency")
plt.title("Emotion Analysis using NLTK")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graph.png")

print("\nGraph saved successfully as graph.png")
