$ErrorActionPreference = "Stop"
$client_id = ""
$client_secret = ""

function Get-Auth {
    param(
        [string]$client_id_auth,
        [string]$client_secret_auth
    )

    $bytes = [System.Text.Encoding]::UTF8.GetBytes("$client_id_auth`:$client_secret_auth")
    $base_64_auth = [Convert]::ToBase64String($bytes)

    $auth_url = "https://accounts.spotify.com/api/token"

    $auth_body = @{
        grant_type = "client_credentials"
    }

    $auth_headers = @{
        Authorization = "Basic $base_64_auth"
    }

    try {
        $token_response = Invoke-RestMethod -Uri $auth_url -Method Post -Headers $auth_headers -Body $auth_body -ContentType "application/x-www-form-urlencoded"


        $token = $token_response.access_token

        return $token
    }
    catch {
        Write-Error "Error when retrieving access token"
    }
}

function Get-Artist {
    param(
        [string]$artist_name,
        [string]$artist_auth
    )

    $artist_url = "https://api.spotify.com/v1/search?q=$artist_name&type=artist&limit=1"

    $artist_headers = @{
        Authorization = "Bearer $artist_auth"
    }
    try {

        $artist_response = Invoke-RestMethod -Method Get -Uri $artist_url -Headers $artist_headers

        $id = $artist_response.artists.items[0].id

        return $id
    }
    catch {
        Write-Error "Error when retrieving Artist ID $_"
    }
}

function Get-Song {
    param(
        [string]$artist_id,
        [string]$song_auth
    )

    $song_url = "https://api.spotify.com/v1/artists/$artist_id/top-tracks?market=GB"

    $song_headers = @{
        Authorization = "Bearer $song_auth"
    }

    try {

        $song_response = Invoke-RestMethod -Method Get -Uri $song_url -Headers $song_headers

    }
    catch {
        Write-Error "Error when retrieving songs $_"
    }

    $song_dict = @{}

    foreach ($song in $song_response.tracks) {
        $song_dict[$song.name] = $song.id
    }

    return $song_dict
}

$access_token = Get-Auth -client_id_auth $client_id -client_secret_auth $client_secret
$bearer_headers = @{
        Authorization = "Bearer $access_token"
    }
$data = Import-Csv -Path "C:\Users\IssyDeBurnay-Ford\Documents\Artist.csv"
$data | Format-Table

foreach($row in $data) {
    $artist = $row.artist
    Write-Output "artist $artist"
    Write-Output "access token $access_token"

    $artist_id = Get-Artist -artist_name $artist -artist_auth $access_token

    $songs = Get-Song -artist_id $artist_id -song_auth $access_token

    $csv_rows = foreach ($song in $songs.GetEnumerator()) {
        [PSCustomObject]@{
            artist_name = $artist
            artist_id = $artist_id
            song_name = $song.Key
            song_id = $song.Value
        }
    }

    $csv_rows | Export-Csv -Path "C:\Users\IssyDeBurnay-Ford\Documents\spotify_output.csv" -Append -NoTypeInformation
}