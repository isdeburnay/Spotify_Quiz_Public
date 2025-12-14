"""
assuming db is something like:
CREATE TABLE quiz_responses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    acousticness TINYINT NOT NULL,
    danceability TINYINT NOT NULL,
    loudness TINYINT NOT NULL,
    valence TINYINT NOT NULL,
    tempo TINYINT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""
import mysql.connector
from mysql.connector import Error
from config.config import DB_CONFIG  # or whatever you used before

def get_connection():
    """Match this to however you did it in add_booking."""
    return mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"],
        auth_plugin="mysql_native_password"
    )

"""
LUCY
This functions assumes there is a db table to insert into, however the values passed can be used to create an object im sure!
"""

def add_quiz_response(acousticness, danceability, loudness, valence, tempo):
    """
    Insert a quiz response row and return a result dict.
    Mirrors the style of your existing add_booking().
    """
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        sql = """
            INSERT INTO quiz_responses (acousticness, danceability, loudness, valence, tempo)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (acousticness, danceability, loudness, valence, tempo)
        )
        conn.commit()

        return {
            "message": "Quiz response saved successfully.",
            "quiz_response_id": cursor.lastrowid,
            "answers": {
                "acousticness": acousticness,
                "danceability": danceability,
                "loudness": loudness,
                "valence": valence,
                "tempo": tempo,
            },
        }

    except Error as err:
        # Same pattern as your previous db_utils
        raise RuntimeError(f"Database error while saving quiz response: {err}")

    finally:
        if conn is not None and conn.is_connected():
            conn.close()
