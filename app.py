import streamlit as st
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle
import requests
import base64
from googleapiclient.discovery import build

# Load the preprocessed data
new_df = pickle.load(open('models/musicrec.pkl', 'rb'))
similarity = pickle.load(open('models/similarities.pkl', 'rb'))

# Function to get song details from iTunes Search API (free, no auth needed)
def get_song_details(song_name):
    url = 'https://itunes.apple.com/search'
    params = {'term': song_name, 'media': 'music', 'limit': 1}
    response = requests.get(url, params=params)
    if response.status_code != 200:
        print(f"iTunes search failed [{response.status_code}]: {response.text}")
        return None
    results = response.json().get('results', [])
    if not results:
        return None
    song_info = results[0]
    # artworkUrl100 is the largest size iTunes gives by default; bump it up
    song_poster = song_info.get('artworkUrl100')
    if song_poster:
        song_poster = song_poster.replace('100x100bb', '600x600bb')
    return song_poster


# Define recommendation function
def recommend(song):
    song_index = new_df[new_df['title'] == song].index[0]
    distances = similarity[song_index]
    recommended_songs = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommendations = []
    for i in recommended_songs:
        song_name = new_df.iloc[i[0]].title
        song_poster = get_song_details(song_name)
        recommendations.append({'song_name': song_name, 'song_poster': song_poster})
    return recommendations

# # Streamlit UI
st.title('Music Recommender')

selected_song = st.selectbox('Select a song:', new_df['title'].tolist())

if st.button('Recommend'):
    recommendations = recommend(selected_song)


    cols = st.columns(5)
    for i, song in enumerate(recommendations):
        with cols[i % 5]:
            st.write(f"{song['song_name']}")
            if song['song_poster']:
                st.image(song['song_poster'])