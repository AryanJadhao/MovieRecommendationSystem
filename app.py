import streamlit as st
import pickle

movies_list = pickle.load(open('movies.pkl','rb'))
movies = movies_list['title'].values

similarity = pickle.load(open('similarity.pkl','rb'))

st.title('Movie Recommendation System')

option = st.selectbox(
    'Select the movie you would like to recommend',
    (movies)
)

def recommend(movie):
    movie_index = movies_list[movies_list['title'] == movie].index[0]
    distances = similarity[movie_index]
    sorted_movies = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movie = []
    for i in sorted_movies:
        recommended_movie.append(movies_list.iloc[i[0]].title)
    return recommended_movie

if st.button('Recommend'):
    recommendations = recommend(option)

    for i in recommendations:
        st.write(i)