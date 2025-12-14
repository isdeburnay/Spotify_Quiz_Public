import mysql.connector
from config.config import DB_CONFIG
import mysql.connector # imports MySQL Python connector
from mysql.connector import Error # imports Error class for handling db specific exception
from dotenv import load_dotenv # imports a function to load env variables from .env file
import os # python library to interact with operating system

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)
load_dotenv() # loads all variables from .env to access via os.getenv()

# reads db credentials and db name from env variables, use these to establish connection to MySQL db
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# connection to db
def get_connection():
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySql: {e}")
        return None

# execute SQL query with multiple rows of data
def execute_many(query, data):
    connection = get_connection()
    if connection is None:
        return
    cursor = connection.cursor()
    try:
        cursor.executemany(query, data) # executes same query multiple times, once for each tuple in data
        connection.commit()
        print(f"{cursor.rowcount} rows inserted.")
    except Error as e:
        print(f"Error executing query: {e}")
        connection.rollback() # undoes any changes made so db isn't left in inconsistent state
    finally:
        cursor.close()
        connection.close()