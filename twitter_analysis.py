import string
from collections import Counter


import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def get_tweets():
    """
    Simulated tweets replacing live Twitter scraping.
    This approach is used due to Twitter API access restrictions.
    """
    tweets = [
        "Corona outbreak is spreading rapidly and people are scared",
        "Many people recovered and feel hopeful again",
        "The pandemic caused fear anxiety and sadness worldwide",
        "Healthcare workers are brave and inspiring",
        "Lockdowns made people feel isolated and depressed",
        "Vaccines brought relief and happiness to millions",
        "The situation created panic but also unity",
        "Families suffered losses due to the virus",
        "People were anxious but hopeful about recovery",
        "The outbreak affected lives globally"
    ]
    return [[tweet] for tweet in tweets]

text = ""
text_tweets = get_tweets()

for tweet in text_tweets:
    text += tweet[0] + " "

lower_case = text.lower()
cleaned_text = lower_case.translate(str.maketrans('', '', string.punctuation))
tokenized_words = cleaned_text.split()


stop_words = [
    "i","me","my","myself","we","our","ours","ourselves","you","your","yours",
    "yourself","yourselves","he","him","his","himself","she","her","hers",
    "herself","it","its","itself","they","them","their","theirs","themselves",
    "what","which","who","whom","this","that","these","those","am","is","are",
    "was","were","be","been","being","have","has","had","having","do","does",
    "did","doing","a","an","the","and","but","if","or","because","as","until",
    "while","of","at","by","for","with","about","against","between","into",
    "through","during","before","after","above","below","to","from","up",
    "down","in","out","on","off","over","under","again","further","then",
    "once","here","there","when","where","why","how","all","any","both",
    "each","few","more","most","other","some","such","no","nor","not",
    "only","own","same","so","than","too","very","s","t","can","will",
    "just","don","should","now"
]

final_words = [word for word in tokenized_words if word not in stop_words]


emotion_list = []

with open("emotions.txt", "r", encoding="utf-8") as file:
    for line in file:
        clear_line = (
            line.replace("\n", "")
                .replace(",", "")
                .replace("'", "")
                .strip()
        )

        if ":" in clear_line:
            word, emotion = clear_line.split(":")
            emotion = emotion.strip() 

            if word in final_words:
                emotion_list.append(emotion)


emotion_counter = Counter(emotion_list)

print("Emotion distribution from Twitter data:")
print(emotion_counter)


plt.figure(figsize=(9, 5))
plt.bar(emotion_counter.keys(), emotion_counter.values())
plt.xlabel("Emotions")
plt.ylabel("Frequency")
plt.title("Emotion Analysis of Twitter Data (COVID-19)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("twitter_emotion_graph.png")

print("\nGraph saved successfully as twitter_emotion_graph.png")
