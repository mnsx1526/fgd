import streamlit as st
import pickle
import pandas as pd 
import requests

def fetch_poster(movie_id):
    response = requests.get('543362d7695aa8195a12c9d2f38fd08dhttps://api.themoviedb.org/3/movie/{}?api_key=543362d7695aa8195a12c9d2f38fd08d&language=en-US'.format(movie_id))
    data = response.json()
    return 'https://image.tmdb.org/t/p/w500/' + data['poster_path']

def recommend(movie):
    movie_index = movie[movie['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)),reverse = True, key = lambda x:x[1])[1:6]

    recommended_movies = []
    recommended_movies_poster = []
    for i in movies_list:
        movie_id = movie.iloc[i[0]].movie_id
        #fetch poster from 
        recommended_movies.append(movie.iloc[i[0]].title)
        recommended_movies_poster.append(fetch_poster(i[0]))
    return recommended_movies,recommended_movies_poster
        
similarity = pickle.load('similarity.pkl','rb')

movies_dict = pickle.load('moviesdict.pkl','rb')
movies = pd.DataFrame(movies_dict)
st.title('FlickFinder')

selected_movies_name = st.selectbox(
    'How would you like to be contacted',
    movies['title'].values)

if st.button('Recommend'):
    names, posters = recommend(selected_movies_name)
    col1,col2,col3,col4,col5 = st.beta_columns(5)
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
        st.text(names[4] )
        st.image(posters[4])
        