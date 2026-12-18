
import pandas as pd
from planning_ml.config import DATA_PATH



### Function to load csv file from data folder. Eventually, this will be replaced with a function to download updated data.

def load_data():
    return pd.read_csv(DATA_PATH)
