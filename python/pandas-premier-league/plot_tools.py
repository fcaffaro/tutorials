import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib import ticker
from matplotlib import gridspec
from clean_tools import clean_df
import seaborn as sns
from sklearn import datasets

sns.set()

colours = ['#2e8ad8', '#cd3785', '#c64c00', '#889a00']

def parallel_coordinates(df, cols, class_col):
    temp = df[cols].copy()
    mins = temp.min()
    ranges = temp.max() - mins
    temp = (temp - mins)/ranges
    x = [i for i, _ in enumerate(cols)]

    # Create (X-1) sublots along x axis
    fig, axes = plt.subplots(1, len(x) - 1, sharey=False, figsize=(15, 5), gridspec_kw = {'wspace':0, 'hspace':0})


    # Plot each row
    for i, ax in enumerate(axes):
        for idx in temp.index:
            ax.plot(x, temp.loc[idx, cols])
        ax.set_xlim([x[i], x[i + 1]])

    for dim, ax in enumerate(axes):
        ax.xaxis.set_major_locator(ticker.FixedLocator([dim]))
        col = cols[dim]
        set_ticks_for_axis(temp, dim, ax, ticks=6, min_val=mins[col], val_range=ranges[col])
        ax.set_xticklabels([cols[dim]])

    # Move the final axis' ticks to the right-hand side
    ax = plt.twinx(axes[-1])
    dim = len(axes)
    ax.xaxis.set_major_locator(ticker.FixedLocator([x[-2], x[-1]]))
    set_ticks_for_axis(temp, dim, ax, ticks=6)
    ax.set_xticklabels([cols[-2], cols[-1]])

    # Remove space between subplots
    # fig.subplots_adjust(wspace=100)

    # Add legend to plot
    # plt.legend(
    #     df[class_col].cat.categories,
    #     bbox_to_anchor=(1.2, 1), loc=2, borderaxespad=0.)

    plt.title("Values of car attributes by MPG category")

    plt.show()

# Set the tick positions and labels on y axis for each plot
# Tick positions based on normalised data
# Tick labels are based on original data
def set_ticks_for_axis(df, dim, ax, ticks, min_val = 0, val_range = 0):
    step = val_range / float(ticks - 1)
    tick_labels = [round(min_val + step * i, 2) for i in range(ticks)]
    norm_min = df[df.columns[dim]].min()
    norm_range = np.ptp(df[df.columns[dim]])
    norm_step = norm_range / float(ticks - 1)
    ticks = [round(norm_min + norm_step * i, 2) for i in range(ticks)]
    ax.yaxis.set_ticks(ticks)
    ax.set_yticklabels(tick_labels)


def peano_hilbert(R, D, L, U, level):
    if level > 0:
        peano_hilbert(D,R,U,L, level-1)
        draw(R)
        peano_hilbert(R,D, L, U, level - 1)
        draw(D)
        peano_hilbert(R, D, L, U, level - 1)
        draw(L)
        peano_hilbert(U,L,D,R, level -1)

def draw(dir, x, y):
    if dir == 'D':
        set_pixel()

if __name__ == '__main__':
    premier_league_table = pd.read_html("https://en.wikipedia.org/wiki/2019%E2%80%9320_Premier_League")[4]
    premier_league_table = clean_df(premier_league_table, set_rows_indexes=0)
    print(premier_league_table.head())
    parallel_coordinates(premier_league_table, ['W','D','L', 'GF','GA', 'Pts'], 'Pts')
    iris = datasets.load_iris()
    data = pd.DataFrame(iris['data'], columns=iris['feature_names'])
    data['target'] = iris['target']
    parallel_coordinates(data, iris['feature_names']+['target'], 'target')