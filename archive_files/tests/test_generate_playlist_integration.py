from archive_files.queries import PlaylistGenerator

def main():
    # example quiz answers
    example_answers = {
        "q1": "agree",
        "q2": "strongly agree",
        "q3": "disagree",
        "q4": "neutral",
        "q5": "agree",
    }

    generator = PlaylistGenerator()

    # generate playlist (automatically saves to recommendations table)
    playlist = generator.generate_playlist(example_answers)

    if not playlist:
        print("No matching songs found!")
        return

    # print playlist results
    print("\nPLAYLIST RESULTS:")
    for track in playlist:
        print(f"- {track['name']} ({track['spotify_track_id']}) [score={round(track['score'], 3)}]")

if __name__ == "__main__":
    main()


"""
results 1 : 
IDEAL TARGET VALUES:
acousticness: 0.7402515725
danceability: 0.974
loudness: -18.77425
valence: 0.5025499999999999
tempo: 173.75150000000002

PLAYLIST RESULTS:
- Islands in the Stream (4mnOVRRXsaqg9Nb041xR8u)  [score=0.726]
- Please Stay (2PehCKKeDxSVeOnkLuhp5l)  [score=0.7]
- I Just Don't Think That You Like Me That Much Anymore (3sOomv8uddEodgJAOOq88f)  [score=0.741]
- Here You Come Again (6H7nDglS6xWpRidbhMwI2L)  [score=0.702]
- Golden - Acapella (3RUVLIRUNA3KHLt8pd8PL6)  [score=0.708]
- ingydar (5CpH0bwau1sW8vtTBQ8Erc)  [score=0.765]
- Orlando (4W4JltbNYcwYP4U1C9ZzOb)  [score=0.712]
- Cansada (1MFSMnGYpgwkHcqCkv0AGq)  [score=0.728]
- 7 rings (6ocbgoVGwYJhOv1GgI9NsF)  [score=0.769]
- It's Called: Freefall (2IRjyyiU5P9WnmXJKcnwww)  [score=0.709]

results 2:
IDEAL TARGET VALUES:
acousticness: 0.7402515725
danceability: 0.974
loudness: -18.77425
valence: 0.5025499999999999
tempo: 173.75150000000002

PLAYLIST RESULTS:
- Blue Dream (4Y8MG7qcAMk7JB7Eebpcvu)  [score=0.716]
- So Easy (To Fall In Love) (6sGIMrtIzQjdzNndVxe397)  [score=0.759]
- living room flow - Bonus (4Li8dc3ucCesQJMKErU5zM)  [score=0.719]
- Motion Sickness (5xo8RrjJ9CVNrtRg2S3B1R)  [score=0.714]
- Lobo Rouco (3aIAGGkdlLC1DCXaq6BTna)  [score=0.744]
- 7 rings (6ocbgoVGwYJhOv1GgI9NsF)  [score=0.769]
- Army Dreamers - 2018 Remaster (135ArLV1euyyeegU9D8HVR)  [score=0.855]
- Cloudbusting (373vZ0g1dpWaUcrbh0WKhd)  [score=0.758]
- Ain't No Sunshine (Time After Time) (4kxC8W2KEFkbhknjgcIwcD)  [score=0.719]
- happier (2tGvwE8GcFKwNdAXMnlbfl)  [score=0.735]

results 3:
IDEAL TARGET VALUES:
acousticness: 0.7402515725
danceability: 0.974
loudness: -18.77425
valence: 0.5025499999999999
tempo: 173.75150000000002

PLAYLIST RESULTS:
- Bullseye (with Hozier) (6hwzlorpMDQsHtIhwoNPP9)  [score=0.735]
- Robbed (6xft4ovLvZ3gqNJdSlq7AF)  [score=0.722]
- Deep End (555CH6CnGJRqO37pqA30vW)  [score=0.738]
- 7 rings (6ocbgoVGwYJhOv1GgI9NsF)  [score=0.769]
- Running Up That Hill (A Deal With God) (1PtQJZVZIdWIYdARpZRDFO)  [score=0.707]
- The Gold - Phoebe Bridgers Version (7qcXUzPwoxSBFxjTbNrV0B)  [score=0.7]
- forwards beckon rebound (6PBanBy8L1K2Ry4UN186XH)  [score=0.75]
- Ain't No Sunshine (Time After Time) (4kxC8W2KEFkbhknjgcIwcD)  [score=0.719]
- Cansada (1MFSMnGYpgwkHcqCkv0AGq)  [score=0.728]
- Please Stay (2PehCKKeDxSVeOnkLuhp5l)  [score=0.7]
"""