# Importing pandas and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

# Read in the Netflix CSV as a DataFrame
netflix_df = pd.read_csv("netflix_data.csv")

# Create a new column for the release decade
netflix_df['release_decade'] = netflix_df['release_year']//10*10

# Calculate the mode, median, and shortest and longest movies by decade
common_duration = netflix_df.groupby('release_decade')['duration'].apply(lambda x: x.mode()[0]).reset_index(name='common_duration')
shortest_movie = netflix_df.loc[netflix_df.groupby('release_decade')['duration'].idxmin()]
longer_movie = netflix_df.loc[netflix_df.groupby('release_decade')['duration'].idxmax()]
median_duration = netflix_df.groupby('release_decade')['duration'].median().reset_index()
median_duration[['duration', 'release_decade']] = median_duration[['duration', 'release_decade']].astype(int)

# Create a function to export tables and bar charts as PNG files
def export_table_png(df, nombre_archivo, titulo):

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.axis('off')
    ax.set_title(titulo)
    tabla = ax.table(colLabels = ['Release Decade', 'Movie Title', 'Duration (minutes)'], cellText=df.values, loc='center', 
                     bbox=[0, 0, 1, 1], colWidths = [0.2, 0.6, 0.2])
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(8)
    plt.savefig(nombre_archivo, bbox_inches='tight', dpi=300)
    plt.close()

def export_bar_chart_png(df, x_col, y_col, nombre_archivo, titulo, label_x, label_y):

    fig, ax = plt.subplots(figsize=(10, 6))
    barras = ax.bar(x=df[x_col], height=df[y_col], width=5)
    ax.set_title(titulo)
    ax.set_xlabel(label_x)
    ax.set_ylabel(label_y)
    ax.bar_label(barras, padding=2)
    ax.spines[['top', 'right']].set_visible(False)
    plt.savefig(nombre_archivo, bbox_inches='tight', dpi=300)
    plt.close()

# Export the tables and bar charts as PNG files
export_table_png(shortest_movie[['release_decade', 'title', 'duration']], 'shortest_movies.png', 'Shortest Movies by Decade')
export_table_png(longer_movie[['release_decade', 'title', 'duration']], 'longest_movies.png', 'Longest Movies by Decade')

export_bar_chart_png(median_duration, 'release_decade', 'duration', 'median_duration_decades.png', 
                     'Median Movie Duration by Decade', 'Release Decade', 'Duration (minutes)')
export_bar_chart_png(common_duration, 'release_decade', 'common_duration', 'common_duration_decades.png', 
                     'Most Common Movie Duration by Decade', 'Release Decade', 'Duration (minutes)')
