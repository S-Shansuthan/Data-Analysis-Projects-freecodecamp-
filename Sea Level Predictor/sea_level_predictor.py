import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']
    fig,ax = plt.subplots(figsize = (12,12))

    plt.scatter(x,y)

    # Create first line of best fit
    reg = linregress(x,y)

    x_pred = pd.Series([i for i in range(1880,2050)])
    y_pred = reg.slope*x_pred + reg.intercept
    plt.plot(x_pred,y_pred,'r')

    # Create second line of best fit
    reg2 = linregress(new_x,new_y)

    x_pred2 = pd.Series([i for i in range(2000,2051)])
    y_pred2 = reg2.slope*x_pred2 + reg2.intercept
    plt.plot(x_pred2,y_pred2,'blue')

    # Add labels and title
    ax.set_xlabel('Year',fontsize = 18)
    ax.set_ylabel('Sea level (inches)',fontsize = 18)
    ax.set_title('Rise in Sea level',fontsize = 18)
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()