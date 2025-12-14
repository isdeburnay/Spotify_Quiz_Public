CREATE DATABASE IF NOT EXISTS playlist_generator;

USE playlist_generator;

-- Stores artist information from Spotify
-- Artists are pre-selected female artists
CREATE TABLE IF NOT EXISTS artists (
	artist_id INT AUTO_INCREMENT PRIMARY KEY,
    spotify_artist_id VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL
);

-- Catalogue of all tracks used for playlist generation
CREATE TABLE IF NOT EXISTS tracks (
	track_id INT AUTO_INCREMENT PRIMARY KEY,
    spotify_track_id VARCHAR(50) UNIQUE NOT NULL,
	artist_id INT NOT NULL,
    name VARCHAR(255) NOT NULL,
    
    -- Spotify audio features relevant to quiz questions
    acousticness FLOAT,
    danceability FLOAT,
    loudness FLOAT,
    valence FLOAT,
	tempo FLOAT,
    
    FOREIGN KEY (artist_id) REFERENCES artists(artist_id)
);

-- Stores the final recommended tracks after quiz filtering
CREATE TABLE IF NOT EXISTS recommendations (
	playlist_id INT AUTO_INCREMENT PRIMARY KEY,
    spotify_track_id VARCHAR(50) NOT NULL
);
