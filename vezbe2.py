import pandas as pd


def load_data():
    df_alltime = pd.read_csv('spotify_alltime_top100_songs.csv')
    df_artists = pd.read_csv('spotify_wrapped_2025_top50_artists.csv')
    df_songs = pd.read_csv('spotify_wrapped_2025_top50_songs.csv')
    return df_alltime, df_artists, df_songs


def display_basic_info(df):
    print(df.head())
    print(df.columns)
    print(df.isnull().sum())
    print(df.dtypes)


def filter_pop_artists(df):
    return df[df['primary_genre'].str.contains('Pop', case=False)]


def count_genres(df):
    return df['primary_genre'].value_counts()


def get_top_5_countries(df):
    return df['country'].value_counts().head(5)


def sort_artists_by_grammys(df):
    return df.sort_values(by='grammy_wins', ascending=False)


def get_low_follower_artists(df):
    return df[df['followers_millions'] < 20]


def group_artists_by_gender(df):
    return df.groupby('gender').size()


def get_avg_grammys_by_gender(df):
    return df.groupby('gender')['grammy_wins'].mean()


def get_top_5_artists_frequency(df):
    return df['artist'].value_counts().head(5)


def get_total_streams_per_artist(df):
    return df.groupby('artist')['streams_2025_billions'].sum()


def get_avg_bpm_by_genre(df):
    df_exp = df.assign(primary_genre=df['primary_genre'].str.split('/')).explode('primary_genre')
    return df_exp.groupby('primary_genre')['bpm'].mean()


def sort_songs_by_year(df):
    return df.sort_values(by='release_year')


def get_avg_danceability_by_genre(df):
    df_exp = df.assign(primary_genre=df['primary_genre'].str.split('/')).explode('primary_genre')
    return df_exp.groupby('primary_genre')['danceability'].mean()


def get_top_5_acoustic_songs(df):
    return df.nlargest(5, 'acousticness')


def count_country_appearances(df):
    return df['artist_country'].value_counts()


def get_avg_acousticness_by_genre_alltime(df):
    df_exp = df.assign(primary_genre=df['primary_genre'].str.split('/')).explode('primary_genre')
    return df_exp.groupby('primary_genre')['acousticness'].mean()


def get_songs_per_decade(df):
    df['decade'] = (df['release_year'] // 10) * 10
    return df['decade'].value_counts().sort_index()


def get_pop_rock_artists(df):
    return df[df['primary_genre'].str.contains('Pop Rock', case=False)]['artist'].unique()


def get_explicit_artists(df):
    return df[df['explicit'] == True]['artist'].unique()


def sort_alltime_by_bpm(df):
    return df.sort_values(by='bpm')


def get_duets(df):
    return df[df['artist'].str.contains(r' & | ft\. | feat\. | with ', case=False)]


def check_overlapping_songs(df_wrapped, df_alltime):
    return df_wrapped[df_wrapped['song_title'].isin(df_alltime['song_title'])]


if __name__ == "__main__":
    df_at, df_wa, df_ws = load_data()

    display_basic_info(df_at)

    print(filter_pop_artists(df_wa))
    print(get_top_5_countries(df_wa))
    print(get_avg_grammys_by_gender(df_wa))

    print(get_top_5_artists_frequency(df_ws))
    print(get_avg_bpm_by_genre(df_ws))

    print(get_songs_per_decade(df_at))
    print(get_duets(df_at))

    print(check_overlapping_songs(df_ws, df_at))