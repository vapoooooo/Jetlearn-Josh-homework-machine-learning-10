import pandas as pd
import numpy as np

data = pd.read_csv('spotify_alltime_top100_songs.csv')
print(data.head())
print(data.info())

v = data['total_streams_billions']
m = v.quantile(0.9)
r = data['danceability']
c = r.mean()

print(m)

weighted = np.around((v/(v+m))*r + (m/(v+m))*c, 3)

data['weighted_rating'] = weighted
print(data.head())

sortrating = data.sort_values('weighted_rating', ascending = False)

print(sortrating)

sortdata = sortrating[['song_title','weighted_rating']]
print(sortdata.head(15))