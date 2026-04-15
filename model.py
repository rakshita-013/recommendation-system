import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("data.csv")

# Combine text (title + description)
df["content"] = df["title"] + " " + df["description"]

# TF-IDF Vectorization
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["content"])

# Cosine similarity matrix
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

def get_recommendations(user_input):
    user_vec = vectorizer.transform([user_input])

    scores = cosine_similarity(user_vec, tfidf_matrix)[0]

    top_indices = scores.argsort()[-5:][::-1]

    results = []
    for i in top_indices:
        results.append(df.iloc[i]["title"])

    return results