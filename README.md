# 🎵 Music Recommendation

A content-based music recommendation system built with Python and Streamlit. Pick a song and get five similar ones, with cover art.

## Features
- Choose any song from the dataset
- Get 5 similar song recommendations
- Cover art fetched from the iTunes Search API (no API key needed)

## How It Works
1. Each song's artists, genre, album and rating are combined into tags.
2. `CountVectorizer` turns the tags into vectors.
3. Cosine similarity finds the closest songs.

## Tech Stack
Python, Pandas, NumPy, scikit-learn, Streamlit, Requests

## Project Structure
- `app.py`: Streamlit web app
- `model.py`: data preprocessing and model building
- `ex.csv`: song dataset
- `models/`: saved song data and similarity matrix

## Run Locally
    git clone https://github.com/Pooja-jaggi/Music-Recommendation.git
    cd Music-Recommendation
    pip install streamlit pandas numpy scikit-learn requests google-api-python-client
    streamlit run app.py

## Author
[Pooja](https://github.com/Pooja-jaggi)
