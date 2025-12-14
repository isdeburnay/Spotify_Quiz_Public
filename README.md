![SFG_Title_ss.png](Images/SFG_Title_ss.png)

[![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=fff)](#) [![Jira](https://img.shields.io/badge/Jira-0052CC?logo=jira&logoColor=fff)](#) [![Slack](https://img.shields.io/badge/Slack-4A154B?logo=slack&logoColor=fff)](#) [![PyCharm](https://img.shields.io/badge/PyCharm-000?logo=pycharm&logoColor=fff)](#) [![Canva](https://img.shields.io/badge/Canva-%2300C4CC.svg?&logo=Canva&logoColor=white)](#) [![Flask](https://img.shields.io/badge/Flask-000?logo=flask&logoColor=fff)](#) [![HTML](https://img.shields.io/badge/HTML-%23E34F26.svg?logo=html5&logoColor=white)](#) [![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=000)](#) [![JSON](https://img.shields.io/badge/JSON-000?logo=json&logoColor=fff)](#) [![Markdown](https://img.shields.io/badge/Markdown-%23000000.svg?logo=markdown&logoColor=white)](#)[![PowerShell](https://custom-icon-badges.demolab.com/badge/PowerShell-5391FE?logo=powershell-white&logoColor=fff)](#)  [![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](#) [![Spotify](https://img.shields.io/badge/Spotify-1ED760?logo=spotify&logoColor=white)](#)

## 📚 Contents

- [What is the Project?](#what-is-the-project)
- [Installations](#installations)
- [Setting up Databases for Windows and Linux](#setting-up-databases-for-windows-and-linux)
  - [Setting up the Database](#setting-up-the-database)
  - [Importing the Artists & Tracks](#importing-the-artists--tracks)
- [Setting up Databases for Mac](#setting-up-databases-for-mac)
  - [Script for Populating Database](#script-for-populating-database)
- [API Endpoints](#api-endpoints)
- [Running The App](#running-the-app)
- [How did we create it?](#how-did-we-create-it)
  - [The Creation Process](#the-creation-process)

---
# What is the Project?
<table><tr><td> This project is a web app that addresses the gender bias in the music streaming industry by generating playlists made exclusively of female artists. Using the Spotify and ReccoBeats APIs, the web app will gather user preferences and create personalised, bias-aware music recommendations. It also uses OAuth to save this generated playlist to a users account. </td></tr></table>

---
# Installations
1. Clone the repository
2. Install Dependencies - `pip install -r requirements.txt` for all packages used in the project. 
3. Update .env with your configuration:
```
DB_HOST=localhost
DB_USER= # Insert your username
DB_PASSWORD= # Insert your password
DB_NAME=playlist_generator # Name of database
```

4. Spotify credentials are required in order to set up the OAuth connection. This involves creating a Web API Spotify developer app, but note this is not needed as part of the set up of the app.

<details>
<summary>Spotify OAuth setup (optional)</summary>
  
1. Navigate to: https://developer.spotify.com/documentation/web-api. 
2. Log in with your Spotify Account and then navigate here: https://developer.spotify.com/dashboard.
3. Then click create app.
4. Give this a relevant name and description, and set your redirect URI to be your relevant base URL /authcallback. For example, http://127.0.0.1:5000/authcallback.
5. Then tick Web API for the 'Which API/SDK are you planning to use?'.
6. Finally tick to agree with Spotify's Terms of Service and save.
7. You can then use your Client ID and secret as global variables within the `auth/auth_config.py` file.
</details>

---
# Setting up Databases for Windows and Linux:
[![Windows](https://custom-icon-badges.demolab.com/badge/Windows-0078D6?logo=windows11&logoColor=white)](#) [![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)](#)
<details>
<summary> Setting up the Database </summary>

Open the file at `db\schema\playlist_generator_db.sql`. Run each SQL statement to create the database as well as the tables. There should be 3 tables for you to create.  `artists`, `tracks`, and `recommendations`.

</details>

<details>
  <summary>Importing the Artists & Tracks </summary>

### Importing the Artists
1. It is **imperative** artists is uploaded **first** in the database. To do this refresh your schemas on the left, then `right-click` on the `artists` table, and select `Table Data Import Wizard`.
2. Then you will need locate the `artists.csv`, which you will find at `db\data\artist.csv` .
3. When prompted select `Use Existing Table`, ensure you are using `playlist_generator.artists`.
4. Next ensure the configure settings are correct. `spotify_artist_id` matches `spotify_artist_id` and `name` matches `name`.
5. After this continue clicking `Next`, and it will be imported.
   6. This can be checked by running `SELECT * FROM artists;`


![rerecorded_artists_import.gif](Images/rerecorded_artists_import.gif)

---

### Importing the Tracks
1. After uploading artists we can now import the track data. Now `right-click` on the `tracks` table, and select `Table Data Import Wizard`.
2. Then you will need locate the `tracks.csv`, which you will find at `db\data\tracks.csv` .
3. When prompted select `Use Existing Table`, ensure you are using `playlist_generator.tracks` and click next.
4. Now ensure all the source columns and destination columns match and click next.
5. After this continue clicking `Next`, and it will be imported.
   6. This can be checked by running `SELECT * FROM tracks;`.

### Now the database is ready to be queried!

![Import_tracks.gif](Images/Import_tracks.gif)

</details>

---
# Setting up Databases for Mac:
[![macOS](https://img.shields.io/badge/macOS-000000?logo=apple&logoColor=F0F0F0)](#)
<details>
  <summary>Script for Populating Database </summary>

1. **Mac may prove difficult to follow the steps above so we have created a script to populate the database with data.**
2. IMPORTANT: The script relies on the current file structure:
   1. db/data/ contains the CSV files 
   2. db/scripts/ contains this script 
   3. db/db_utils.py provides database connection and helper functions 
   4. Do NOT rename, move, or delete these folders or files. The script uses relative paths 
and imports that depend on this structure, so changing it will break functionality.
3. Run the script `import_cvs.py`. Then you should receive confirmation: 
   1. `Inserting artists...`
   2. `Inserting tracks...`
   3. `CSV data inserted successfully!`

### Now the database is ready to be queried!

</details>

---
## API Endpoints

| Endpoint                         | Method       | Description |
|----------------------------------|--------------|-------------|
| `/`                              | GET          | Serves the landing page |
| `/quiz`                          | GET          | Renders the quiz form |
| `/quiz-response`                 | GET, POST    | Processes quiz answers and renders the generated playlist |
| `/create-playlist/<user_id>`     | GET          | Creates a private Spotify playlist for the user |
| `/playlist-added`                | GET          | Displays playlist creation success or failure |
| `/authcallback`                  | GET          | Handles Spotify OAuth callback, exchanges auth code for token, stores it, and redirects to playlist creation |




---
# Running The App
- Navigating to your root folder where the project is and run `python app.py` in the terminal.
- Alternatively you can navigate to `app.py`, right click and run. 
  - Shortcut: `ctrl+Shift+f10`

> Then open the link it shows in your terminal http://127.0.0.1:5000
> This directs you to the homepage:
> ![homepage.png](Images/homepage.png)

>After you click "start the quiz" it will redirect you to the quiz endpoint:
> ![quiz-endpoint.png](Images/quiz-endpoint.png)
> Here you can answer the questions from ranges `strongly disagree` to `strongly agree`. After this you can click generate playlist and it will generate you an **all-female** playlist!

> Once the quiz has been completed, and you select `Generate Playlist` You will see the following page:
> ![quiz_completed.png](Images/quiz_completed.png)

>The next step is to save to your spotify account. Once you click this button it will redirect you to the Spotify login page:
> ![spotifyouth.png](Images/spotifyouth.png)

> You will receive confirmation on our endpoints that looks like this:
> ![plyls_added_to_spotify_conf.png](Images/plyls_added_to_spotify_conf.png)

>Now, it will be saved to your Spotify account and you can listen to your newly generated playlist!
>![playlist_in_account.png](Images/playlist_in_account.png)
---
### How did we create it?
<details>
<summary><strong>The Creation Process</strong></summary>
<details>
<summary>Skeletal Database Creation</summary>

![DB_diagram.png](Images/DB_diagram.png)


</details>

<details>
<summary>How We Chose Our Catalogue</summary>

+ As a team we created a shared Excel spreadsheet with our favourite female artists. The reasoning was because Spotify doesn't store gender. So we instead had the idea to create our own database full of our favourites which will then be queried later down the line.
+ A script was then run which looked up our artists with 10 of their songs to populate into a CSV file.
</details>

<details>
<summary>How we populated the Database</summary>

+ We were able to grab song and artist ID's from the Spotify API using python which wrote it to a CSV file. 
+ The file was really with over 500+ songs, so we decided to keep it in that format and use the Import Wizard native to MySQL Workbench.
</details>


<details>
<summary>How we Mapped the Audio Features </summary>

+ We unfortunately found we cannot get audio features from the Spotify API because the end point was deprecated.
+ As a work-around we found we can get the same audio features from ReccoBeats API.
+ The script was ran using our list of song ID's and artist ID's in our CSV file.
>   #### What are Audio Features?
> Audio features in the Spotify API are numeric values that describe the musical qualities of a track. Things like danceability, energy, loudness, tempo, valence, and instrumentalness. They help quantify how a song sounds or feels. This was used in our recommendation process in our database.
> 

</details>

<details>
<summary>How We Give Reccommendations </summary>

+ For each quiz answer, we convert the user's choice into a target audio feature value.
+ Every song has real feature values from Spotify.
To measure how close a song is to the user’s ideal preferences, we compare each song’s feature to the target using a normalised squared distance.
+ Squaring the difference penalises large mismatches more strongly, so a song that is perfect in 4 features but very bad in 1 will score lower than one that is consistently close across all features.
+ Songs are sorted by score, the top candidates are selected, shuffled, and written to the recommendations table.
>   #### The Maths Visualised
> ![image.png](Images/image.png)
> ![r_squared-2714973686.png](Images/r_squared-2714973686.png)

</details>



<details>
<summary>API Endpoints</summary>

<details>
<summary>GET /</summary>

> **Purpose:** Serves the main landing page of the application.
> **Notes:**
> + Renders `index.html` from the `custom_templates` directory.
> + Acts as the entry point to the user interface.

</details>

<details>
<summary>GET /quiz</summary>

> **Purpose:** Displays the quiz interface where users provide answers used for playlist generation.
> **Notes:**
> + Renders `form.html`, which contains the quiz form and frontend logic.
> + The form submits user responses.
> + This endpoint only renders the quiz page.

</details>

<details>
<summary>POST /quiz-response</summary>

> **Purpose:** Processes the user's quiz responses, converts them into target audio feature values, and generates a recommended playlist.  
> **Notes:**  
> + Translates quiz answers into audio feature targets using the preference model.  
> + Generates and scores tracks using the playlist generator.  
> + Renders `playlist.html` with the recommended playlist and Spotify redirect link.

</details>

<details>
<summary>GET /create-playlist/&lt;user_id&gt;</summary>

> **Purpose:** Creates a private Spotify playlist for the authenticated user using generated recommendations.  
> **Notes:**  
> + Requires a valid Spotify OAuth access token for the given user.  
> + Fetches recommended tracks from the database.  
> + Creates a private playlist in the user’s Spotify account and adds all tracks.  
> + Redirects to a confirmation page after creation.

</details>

<details>
<summary>GET /playlist-added</summary>

> **Purpose:** Displays a confirmation page indicating whether the Spotify playlist was successfully created.  
> **Notes:**  
> + Reads the playlist creation status from query parameters.  
> + Renders `playlist-added.html` with success or error messaging.

</details>
</details>
</details>


---
```
    ♡  ∩_∩
   ( „• ֊ •„ ) ♡
|￣￣￣U   U￣￣￣￣￣￣￣￣￣￣￣￣￣￣|
|  Thanks for reading the README! |
|＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿|
```
