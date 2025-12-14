import csv # for reading CSV files
import os # for handles file paths
from db.db_utils import execute_many # reusable function to execute SQL queries

"""
this script reads the CSV files 'artists.csv' and 'tracks.csv' from the 'db/data/' folder
and inserts their contents into the MySQL database tables 'artists' and 'tracks'. 
It first truncates the tables to reset AUTO_INCREMENT counters, ensuring IDs start at 1, 
then inserts all rows from the CSV files. INSERT IGNORE is used to safely handle duplicates.

IMPORTANT: The script relies on the current file structure:
- db/data/ contains the CSV files
- db/scripts/ contains this script
- db/db_utils.py provides database connection and helper functions

Do NOT rename, move, or delete these folders or files. The script uses relative paths 
and imports that depend on this structure, so changing it will break functionality.
"""

# insert artists into artists table, and ignore duplicates
insert_artist = "INSERT IGNORE INTO artists (spotify_artist_id, name) VALUES (%s, %s)"

# insert tracks into tracks tables, and ignore duplicates
insert_track = """
INSERT IGNORE INTO tracks 
(spotify_track_id, artist_id, name, acousticness, danceability, loudness, valence, tempo)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

# path of this script
script_dir = os.path.dirname(os.path.abspath(__file__))

# path to the data folder (db/data), relative to this script
data_dir = os.path.join(script_dir, '..', 'data')


def truncate_tables():
    # truncate tracks and artists tables to reset AUTO_INCREMENT counters
    print("Truncating tables...")
    # tracks first because it references artists
    execute_many("SET FOREIGN_KEY_CHECKS = 0;", []) # disable foreign key checks temporarily to avoid errors when truncating
    execute_many("TRUNCATE TABLE tracks;", []) # truncate first as it references artists
    execute_many("TRUNCATE TABLE artists;", []) # truncate first as it references artists
    execute_many("SET FOREIGN_KEY_CHECKS = 1;", []) # re-enable foreign key checks
    print("Tables truncated. AUTO_INCREMENT reset.")


def read_artists_csv(filename):
    """
    - read artists CSV and return list of tuples
    - each tuple matches the order in the INSERT_ARTIST query
    """
    file_path = os.path.join(data_dir, filename)
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        return [tuple(row) for row in reader]


def read_tracks_csv(filename):
    """
    - read tracks CSV and return list of tuples
    - reorders columns to match INSERT_TRACK query
    - converts numeric columns to floats for MySQL compatibility
    """
    file_path = os.path.join(data_dir, filename) # full path to the csv
    data = []
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        for row in reader:
            # map csv columns in correct order for INSERT_TRACK
            artist_id = row[0]
            name = row[1]
            spotify_track_id = row[2]

            # converts numeric values to float
            acousticness = float(row[3])
            danceability = float(row[4])
            loudness = float(row[5])
            valence = float(row[6])
            tempo = float(row[7])

            # add as a tuple in the correct order for SQL insertion
            data.append((spotify_track_id, artist_id, name, acousticness, danceability, loudness, valence, tempo))
    return data


def insert_artists():
    # insert all artists from artists.csv into the artists table
    data = read_artists_csv('artists.csv') # read csv
    execute_many(insert_artist, data) # insert into db


def insert_tracks():
    # insert all tracks from tracks.csv into the tracks table
    data = read_tracks_csv('tracks.csv') # read csv
    execute_many(insert_track, data) # insert into db


if __name__ == "__main__":
    # step 1: clear tables and reset auto increment
    truncate_tables()

    # step 2: insert artists
    print("Inserting artists...")
    insert_artists()

    # step 3: insert tracks
    print("Inserting tracks...")
    insert_tracks()

    # completed it mate
    print("CSV data inserted successfully!")
