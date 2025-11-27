import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Download necessary NLTK data (only needs to be done once)
try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords')
try:
    WordNetLemmatizer().lemmatize('example')
except LookupError:
    nltk.download('wordnet')

# Synthetic news data
data = {
    'source': ['SourceA', 'SourceA', 'SourceB', 'SourceB', 'SourceC', 'SourceC'],
    'date': ['2023-01-01', '2023-01-15', '2023-01-05', '2023-01-20', '2023-01-10', '2023-01-25'],
    'article': [
        "The government announced new economic policies today. These policies are expected to boost growth.",
        "Experts are divided on the effectiveness of the new economic policies. Some fear inflation.",
        "The stock market reacted positively to the new economic policies. Investors are optimistic.",
        "Concerns are rising about the potential negative impacts of the economic policies on small businesses.",
        "A new study shows the positive effects of renewable energy on the environment and economy.",
        "The debate continues on the best approach to combat climate change. Renewable energy is a key part of the solution."
    ]
}
df = pd.DataFrame(data)

# Preprocessing
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def preprocess_text(text):
    text = text.lower()
    text = ''.join([char for char in text if char.isalnum() or char.isspace()])
    words = text.split()
    words = [lemmatizer.lemmatize(word) for word in words if word not in stop_words]
    return ' '.join(words)

df['processed_article'] = df['article'].apply(preprocess_text)

# Topic Modeling
vectorizer = TfidfVectorizer(max_df=0.95, min_df=2, stop_words='english')
X = vectorizer.fit_transform(df['processed_article'])

lda = LatentDirichletAllocation(n_components=2, random_state=42)  # 2 topics
lda.fit(X)

# Assign topics to articles
topic_results = lda.transform(X)
df['topic'] = topic_results.argmax(axis=1)

# Analyze topic prevalence by source
topic_prevalence = df.groupby('source')['topic'].value_counts(normalize=True).unstack()

# Analyze topic prevalence over time (simplified)
df['date'] = pd.to_datetime(df['date'])
topic_trend = df.groupby(['date', 'topic']).size().unstack()

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

# Topic Prevalence by Source
topic_prevalence.plot(kind='bar', ax=axes[0], title='Topic Prevalence by Source')
axes[0].set_ylabel('Proportion')

# Simplified Topic Trend (replace with more sophisticated time series analysis)
if topic_trend is not None:
    topic_trend.plot(ax=axes[1], title='Topic Trend Over Time')
    axes[1].set_ylabel('Number of Articles')
else:
    axes[1].text(0.5, 0.5, 'No data for topic trend', ha='center', va='center')

plt.tight_layout()
plt.show()

print(df)
print(topic_prevalence)
if topic_trend is not None:
    print(topic_trend)
else:
    print("No topic trend data available.")