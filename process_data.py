import numpy as np
import pandas as pd
import ast
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

print("Loading datasets...")
movies = pd.read_csv('data/tmdb_5000_movies.csv')
credits = pd.read_csv('data/tmdb_5000_credits.csv')

print(f"Movies dataset shape: {movies.shape}")
print(f"Credits dataset shape: {credits.shape}")

# Merge datasets
print("\nMerging datasets...")
movies = movies.merge(credits, on='title')

# Select relevant columns
movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]

# Helper function to convert JSON strings to lists
def convert(text):
    L = []
    for i in ast.literal_eval(text):
        L.append(i['name'])
    return L

# Helper function to extract director
def fetch_director(text):
    L = []
    for i in ast.literal_eval(text):
        if i['job'] == 'Director':
            L.append(i['name'])
    return L

# Helper function to remove spaces
def collapse(L):
    L1 = []
    for i in L:
        L1.append(i.replace(" ", ""))
    return L1

print("\nProcessing data...")
# Drop null values
movies.dropna(inplace=True)

# Convert genres and keywords
movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)

# Convert cast (get all cast members, then limit to top 3)
movies['cast'] = movies['cast'].apply(convert)
movies['cast'] = movies['cast'].apply(lambda x: x[0:3])

# Extract director from crew
movies['crew'] = movies['crew'].apply(fetch_director)

# Remove spaces from all list items
movies['cast'] = movies['cast'].apply(collapse)
movies['crew'] = movies['crew'].apply(collapse)
movies['genres'] = movies['genres'].apply(collapse)
movies['keywords'] = movies['keywords'].apply(collapse)

# Convert overview to list of words
movies['overview'] = movies['overview'].apply(lambda x: x.split())

# Create tags by combining all features
movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']

# Create new dataframe with only necessary columns
new = movies.drop(columns=['overview', 'genres', 'keywords', 'cast', 'crew'])

# Convert tags list to string
new['tags'] = new['tags'].apply(lambda x: " ".join(x))

print(f"\nProcessed dataset shape: {new.shape}")
print(f"Sample data:\n{new.head()}")

# Create vectors using CountVectorizer
print("\nCreating feature vectors...")
cv = CountVectorizer(max_features=5000, stop_words='english')
vector = cv.fit_transform(new['tags']).toarray()

print(f"Vector shape: {vector.shape}")

# Calculate cosine similarity
print("\nCalculating cosine similarity matrix...")
similarity = cosine_similarity(vector)

print(f"Similarity matrix shape: {similarity.shape}")

# Create model directory if it doesn't exist
os.makedirs('model', exist_ok=True)

# Save pickle files
print("\nSaving model files...")
pickle.dump(new, open('model/movie_list.pkl', 'wb'))
pickle.dump(similarity, open('model/similarity.pkl', 'wb'))

print("\n✅ Processing complete!")
print("Generated files:")
print("  - model/movie_list.pkl")
print("  - model/similarity.pkl")

# Test the recommendation function
print("\n" + "="*50)
print("Testing recommendation system...")
print("="*50)

def recommend(movie):
    try:
        index = new[new['title'] == movie].index[0]
        distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
        print(f"\nMovies similar to '{movie}':")
        for i in distances[1:6]:
            print(f"  {i[0]+1}. {new.iloc[i[0]].title}")
    except IndexError:
        print(f"Movie '{movie}' not found in dataset")

# Test with a few movies
test_movies = ['Avatar', 'The Dark Knight Rises', 'Inception']
for movie in test_movies:
    if movie in new['title'].values:
        recommend(movie)
    else:
        print(f"\n'{movie}' not found in dataset")
