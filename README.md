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

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Download and Process Dataset
The project uses the TMDB 5000 Movie Dataset. Run these scripts to download and process the data:

```bash
# Download the dataset from Kaggle
python3 download_dataset.py

# Process the data and generate model files
python3 process_data.py
```

This will create:
- `data/` folder with CSV files
- `model/` folder with `movie_list.pkl` and `similarity.pkl`

### 3. Run the Application
```bash
streamlit run app.py
```

The app will be available at `http://localhost:8501`

## How It Works
The system uses cosine similarity to find movies similar to the user's selection based on:
- Movie genres
- Keywords
- Cast members
- Crew (director)
- Overview/description
