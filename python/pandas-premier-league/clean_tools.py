import numpy as np
from fuzzywuzzy import process


def set_cols_names(df, *args):
    '''

    :param df:
    :param args:
        1. index (int or str) of the row to set as columns or list of str to set as columns
    :return: df with new cols names
    '''
    ind = args[0]
    if type(ind) is int:
        df.columns = df.iloc[ind].values
        df.drop(df.iloc[ind].name, inplace = True)
    elif type(ind) is str:
        df.columns = [''] + df[ind].values
        df.drop(ind, inplace=True)

    return df


def set_rows_indexes(df, *args):
    ind = args[0]
    if type(ind) is str:
        df = df.set_index(ind)
    if type(ind) is int:
        df = df.set_index(df.columns[ind])

    return df

def remove_rows(df, *args):
    ind = args[0]

    if type(ind) is int:
        ind = [ind]
    return df.drop(ind)

def remove_cols(df, *args):
    '''

    :param df:
    :param args:
        1. index of columns to remove. Can be int or str to remove a single column. Or a list of int/str to remove more
            columns
        2. implement boolean
    :return:
    '''
    ind = args[0]
    if type(ind) is int:
        ind = [ind]


    mask = np.full(len(df.columns), True)
    for x in ind:
        if type(x) is int:
            mask[x] = False
        elif type(x) is str:
            mask = np.bitwise_and(mask, ~(df.columns == x))

    df = df.loc[:, mask]
    return df

def drop_nan(df, *args):
    ind = args[0]
    if ind == 'column' or ind == 'columns':
        df = df.dropna(axis=1)

    return df


def clean_df(df, **kwargs):
    for func, args in kwargs.items():
        df = globals()[func](df, args)

    return df


def fuzzy_merge(df_1, df_2, key1, key2, threshold=80, limit=1):
    """
    :param df_1: the left table to join
    :param df_2: the right table to join
    :param key1: key column of the left table
    :param key2: key column of the right table
    :param threshold: how close the matches should be to return a match, based on Levenshtein distance
    :param limit: the amount of matches that will get returned, these are sorted high to low
    :return: dataframe with boths keys and matches
    """
    s = df_2[key2].tolist()

    m = df_1[key1].apply(lambda x: process.extract(x, s, limit=limit))
    df_1['matches'] = m

    m2 = df_1['matches'].apply(lambda x: ', '.join([i[0] for i in x if i[1] >= threshold]))
    df_1['matches'] = m2

    return df_1