import pandas as pd
import plotly.express as px


def load_data():
    return pd.read_csv('spotify_alltime_top100_songs.csv')


def plot_top_5_songs_charts(df):
    top5 = df.nlargest(5, 'total_streams_billions')
    px.bar(top5, x='song_title', y='total_streams_billions', title="Top 5 Bar").show()
    px.pie(top5, names='song_title', values='total_streams_billions', title="Top 5 Pie").show()
    px.scatter(top5, x='song_title', y='total_streams_billions', size='total_streams_billions',
               title="Top 5 Scatter").show()


def plot_danceability_energy_scatter(df):
    px.scatter(df, x='danceability', y='energy', size='total_streams_billions',
               color='release_year', hover_name='song_title', title="Danceability vs Energy").show()


def plot_year_histograms(df):
    px.histogram(df, x='release_year', nbins=20, title="Year nbin=20").show()
    px.histogram(df, x='release_year', nbins=50, title="Year nbin=50").show()


def plot_explicit_pie_chart(df):
    px.pie(df, names='explicit', title="Explicit Share").show()


def plot_streams_line_chart(df):
    streams_yr = df.groupby('release_year')['total_streams_billions'].sum().reset_index()
    px.line(streams_yr, x='release_year', y='total_streams_billions', title="Streams Over Time").show()


def plot_bpm_box_plot(df):
    df_exp = df.assign(primary_genre=df['primary_genre'].str.split('/')).explode('primary_genre')
    px.box(df_exp, x='primary_genre', y='bpm', title="BPM by Genre").show()


def plot_bpm_top_10_genres_box(df):
    df_exp = df.assign(primary_genre=df['primary_genre'].str.split('/')).explode('primary_genre')
    top10 = df_exp['primary_genre'].value_counts().head(10).index
    px.box(df_exp[df_exp['primary_genre'].isin(top10)], x='primary_genre', y='bpm', title="BPM Top 10 Genres").show()


def plot_acousticness_valence_scatter(df):
    px.scatter(df, x='acousticness', y='valence', color='artist_country',
               size='total_streams_billions', title="Acousticness vs Valence").show()


def plot_correlation_heatmap(df):
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    px.imshow(numeric_df.corr(), text_auto=True, title="Correlation Heatmap").show()


def plot_3d_scatter_features(df):
    px.scatter_3d(df, x='danceability', y='energy', z='valence', color='primary_genre', title="3D Scatter").show()


if __name__ == "__main__":
    df_plot = load_data()

    plot_top_5_songs_charts(df_plot)
    plot_danceability_energy_scatter(df_plot)
    plot_year_histograms(df_plot)
    plot_explicit_pie_chart(df_plot)
    plot_streams_line_chart(df_plot)
    plot_bpm_box_plot(df_plot)
    plot_bpm_top_10_genres_box(df_plot)
    plot_acousticness_valence_scatter(df_plot)
    plot_correlation_heatmap(df_plot)
    plot_3d_scatter_features(df_plot)