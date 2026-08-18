import pandas as pd

# 1. Load the Data
print("Loading data...")
df = pd.read_json("Streaming_History_Audio_2026.json")


df = df.rename(columns={
    'ts': 'play_time',
    'master_metadata_album_artist_name': 'artist_name',
    'master_metadata_track_name': 'track_name',
    'ms_played': 'ms_played'
})


df['minutes_played'] = df['ms_played'] / 60000


df['play_time'] = pd.to_datetime(df['play_time'])


df['play_time'] = df['play_time'].dt.tz_convert('Africa/Nairobi')


print("\nCalculating your top artists of 2026...\n")


top_artists = df.groupby('artist_name')['minutes_played'].sum().sort_values(ascending=False)


print(top_artists.head(10).round(2))

import matplotlib.pyplot as plt

print("Generating chart...")


top_10 = top_artists.head(10)


plt.figure(figsize=(10, 6))


top_10.plot(kind='bar', color='dodgerblue', edgecolor='black')


plt.title("My Top 10 Most-Played Artists of 2026", fontsize=16, fontweight='bold')
plt.xlabel("Artist", fontsize=12)
plt.ylabel("Total Minutes Played", fontsize=12)


plt.xticks(rotation=45, ha='right')


plt.tight_layout() 

plt.savefig("my_top_artists.png", dpi=300, bbox_inches='tight')
print("Chart saved.")