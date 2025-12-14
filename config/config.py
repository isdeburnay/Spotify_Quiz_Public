import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME")
}

"""
Create a .env file that looks like this and store it in the same place as app.py

DB_HOST=your-localhost
DB_USER=your-username
DB_PASSWORD=your-password
DB_NAME=playlist_generator
"""
