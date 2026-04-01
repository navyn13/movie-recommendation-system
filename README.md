# movie-recommendation-system

A content-based movie recommender system using cosine similarity and the TMDB dataset.

## Features
- Content-based filtering using cosine similarity
- Interactive Streamlit web interface
- Movie poster fetching from TMDB API
- Recommends top 5 similar movies based on user selection

## Technologies Used
- Python
- Streamlit
- Scikit-learn
- Pandas
- TMDB API

## Setup
1. Install required dependencies:
   ```bash
   pip install streamlit pandas scikit-learn requests
   ```

2. Run the application:
   ```bash
   streamlit run app.py
   ```

## How It Works
The system uses cosine similarity to find movies similar to the user's selection based on:
- Movie genres
- Keywords
- Cast members
- Crew (director)
- Overview/description
