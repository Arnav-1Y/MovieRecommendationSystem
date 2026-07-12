import streamlit as st
import pickle
import requests

movies_list = pickle.load(open('movies.pkl', 'rb'))
movies = movies_list['title'].values
similarity = pickle.load(open('similarity.pkl', 'rb'))

def fetch_poster(movie_id):
    # Configuration
    api_key = "83cc6794ab8f52a4186d614744af31f0"
    base_image_url = "https://image.tmdb.org/t/p/"
    image_size = "w500"

    # Request movie details
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
    response = requests.get(url).json()

    # Extract and build poster path
    poster_path = response.get("poster_path")
    if poster_path:
        full_poster_url = f"{base_image_url}{image_size}{poster_path}"
        return full_poster_url
    else:
        return ""

def recommend(movie,movieslist):
    movie_index = movieslist[movieslist['title'] == movie].index[0]
    distances = similarity[movie_index]
    movielist = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for j in movielist:
        movie_id = movieslist.iloc[j[0]].movie_id
        recommended_movies.append(movieslist.iloc[j[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_posters


st.title ('Movie Recommendation System')
selected_movie_name = st.selectbox(
    'Please select a movie?',movies)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name, movies_list)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    with col5:
        st.text(names[4])
        st.image(posters[4])