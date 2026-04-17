import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def helloWorld(num, food):
    """Prints out my favorite number and food

    Args:
        num (int): my favorite number
        food (string): my favorite food
    """
    print(f"My favorite number is {num} and my favorite food is {food}.")

def importDataset(csvFile):
    """Prints out the raw dataframe from any csv file. 

    Args:
        csvFile (file): a csvfile
    """

    return pd.read_csv(csvFile)

def makeFrequencyChart(aDF, aColName): 
    """makes a frequency chart of a column

    Args:
        aDF (data frame): current data frame you are working with
        aColName (string): column you want to make a frequency chart of 
    """
    aDF[aColName].value_counts().plot(kind='bar', figsize=(7,6))
    plt.xlabel(aColName, labelpad=14)
    plt.ylabel("Count", labelpad=14)
    plt.title("Count of People In {aColName} column")

def makeHist(df, col):
    """makes a histogram for the given data frame and column

    Args:
        df (data frame): the current pandas data frame that you are working with
        col (string): the column you want to make a histogram of
    """
    plt.hist(df[col],
         color='darkseagreen',
         edgecolor='white')

    plt.title(f'Distribution for {col}')
    plt.xlabel('Value')
    plt.ylabel('Amount')

    plt.show()

def dataset_summary(df):
    """ Gives a summary of the dataset

    Args:
        df (csvFile): a csvfile of a dataset

    Returns:
        _type_: _description_
    """
    return {
        "shape": df.shape,
        "columns": list(df.columns),
        "missing_values": df.isnull().sum(),
        "dtypes": df.dtypes,
        "duplicates": df.duplicated().sum()
    }

def findCategorialandNumericalCols(df):
    """finds the categorial and numerical columns in a dataframe

    Args:
        df (pandas dataframe): the dataframe to analyze
    """

    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    numerical_cols = df.select_dtypes(include=['number']).columns.tolist()

    return categorical_cols, numerical_cols

def remove_outliers_zscore(df, column, threshold):
    """
    Remove outliers from a dataframe based on z-score.

    :param df: dataframe to remove outliers from
    :param column: column name to check for outliers
    :param threshold: z-score threshold to identify outliers
    """
    threshold = threshold
    z=np.abs((df[column] - df[column].mean()) / df[column].std())
    outlierIndices = np.where(z > threshold)[0]   
    zOutlierDF = df.drop(outlierIndices)
    print("Original DataFrame Shape:", df.shape)
    print("DataFrame Shape after Removing Outliers:", zOutlierDF.shape)
    return zOutlierDF

def printAmtNA(df):
    """prints number of missing values in each column

    Args:
        df: dataframe to check for missing values
    """
    for column in df:
        print(f"{column}: {df[column].isna().sum()} missing values")