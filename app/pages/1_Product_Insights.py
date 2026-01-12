import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# -----------------------------------
# Cached data loader
# -----------------------------------
@st.cache_data(show_spinner=True)
def load_data():
    df = pd.read_csv("../data/sentiment_reviews.csv")

    # Create missing binary sentiment_value column
    if "sentiment_value" not in df.columns:
        df["sentiment_value"] = (df["avg_sentiment_score"] > 0).astype(int)

    return df

# -----------------------------------
st.title("📦 Product Insights Dashboard")

df = load_data()

# -----------------------------------
st.subheader("⭐ Rating Distribution")
fig, ax = plt.subplots(figsize=(8, 4))
sns.countplot(x=df["Score"], ax=ax)
st.pyplot(fig)
plt.close()

# -----------------------------------
st.subheader("💬 Sentiment Distribution per Product")
product_sentiment = df.groupby("ProductId")["avg_sentiment_score"].mean()

fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(product_sentiment, bins=30, ax=ax)
st.pyplot(fig)
plt.close()

# -----------------------------------
st.subheader("☁ Word Cloud of Reviews")
sample_text = " ".join(df["clean_text"].dropna().sample(1500, random_state=42))

wordcloud = WordCloud(width=800, height=400, background_color="white").generate(sample_text)

fig = plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
st.pyplot(fig)
plt.close()
