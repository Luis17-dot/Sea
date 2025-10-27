import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'],
                color='blue', alpha=0.5)

    # Create first line of best fit (1880-2050)
    slope, intercept, r_value, p_value, std_err = linregress(
        df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = np.arange(1880, 2051)
    line_of_best_fit = slope * years_extended + intercept
    plt.plot(years_extended, line_of_best_fit, 'r',
             label='Line of Best Fit (1880-2050)')

    # Create second line of best fit (2000-2050)
    recent_data = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(
        recent_data['Year'], recent_data['CSIRO Adjusted Sea Level'])
    years_extended_recent = np.arange(2000, 2051)
    line_of_best_fit_recent = slope_recent * \
        years_extended_recent + intercept_recent
    plt.plot(years_extended_recent, line_of_best_fit_recent,
             'g', label='Line of Best Fit (2000-2050)')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    # Save plot and return figure for testing
    plt.savefig('sea_level_plot.png')
    return plt.gca()
