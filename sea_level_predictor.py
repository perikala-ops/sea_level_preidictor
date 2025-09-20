# sea_level_predictor.py
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')   # change to actual filename

    # Extract numeric Year from the Time column
    # (the first 4 characters are always the year)
    df['Year'] = df['Time'].str[:4].astype(int)

    # Choose which column to use for sea level values
    # Here I'm using 'GMSL (mo' (monthly GMSL). Adjust if you want smoothed values.
    sea_level_col = 'GMSL (smoothed)'


    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df[sea_level_col], label='Observed data', alpha=0.6)

    # Create first line of best fit (all data)
    slope1, intercept1, *_ = linregress(df['Year'], df[sea_level_col])
    years_all = np.arange(df['Year'].min(), 2051)
    sea_level_all = intercept1 + slope1 * years_all
    plt.plot(years_all, sea_level_all, 'r', label='Fit: all data')

    # Create second line of best fit (year >= 2000)
    df_2000 = df[df['Year'] >= 2000]
    slope2, intercept2, *_ = linregress(df_2000['Year'], df_2000[sea_level_col])
    years_recent = np.arange(2000, 2051)
    sea_level_recent = intercept2 + slope2 * years_recent
    plt.plot(years_recent, sea_level_recent, 'g', label='Fit: 2000+')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (mm)')  # or inches depending on your data
    plt.title('Rise in Sea Level')
    plt.legend()

    # Save plot and return for testing
    plt.savefig('sea_level_plot.png')
    return plt.gca()
