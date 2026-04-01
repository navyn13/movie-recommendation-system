import pickle
import streamlit as st
import requests

def fetch_poster(movie_id):
    """Fetch movie poster from TMDB API"""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500/{poster_path}"
        return None
    except Exception as e:
        st.error(f"Error fetching poster: {e}")
        return None

def recommend(movie):
    """Generate movie recommendations based on cosine similarity"""
    try:
        index = movies[movies['title'] == movie].index[0]
        distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
        recommended_movie_names = []
        recommended_movie_posters = []
        
        for i in distances[1:6]:
            movie_id = movies.iloc[i[0]].movie_id
            poster = fetch_poster(movie_id)
            if poster:
                recommended_movie_posters.append(poster)
                recommended_movie_names.append(movies.iloc[i[0]].title)
        
        return recommended_movie_names, recommended_movie_posters
    except Exception as e:
        st.error(f"Error generating recommendations: {e}")
        return [], []


st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="wide")

st.title('🎬 Movie Recommendation System')
st.markdown("### Discover movies similar to your favorites!")

try:
    movies = pickle.load(open('model/movie_list.pkl', 'rb'))
    similarity = pickle.load(open('model/similarity.pkl', 'rb'))
except FileNotFoundError:
    st.error("Model files not found. Please ensure 'model/movie_list.pkl' and 'model/similarity.pkl' exist.")
    st.stop()

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown:",
    movie_list
)

if st.button('Show Recommendations', type="primary"):
    with st.spinner('Finding similar movies...'):
        recommended_movie_names, recommended_movie_posters = recommend(selected_movie)
    
    if recommended_movie_names:
        st.success(f"Movies similar to **{selected_movie}**:")
        col1, col2, col3, col4, col5 = st.columns(5)
        
        for col, name, poster in zip([col1, col2, col3, col4, col5], 
                                      recommended_movie_names, 
                                      recommended_movie_posters):
            with col:
                st.subheader(name)
                st.image(poster, use_container_width=True)
    else:
        st.warning("No recommendations found. Please try another movie.")





