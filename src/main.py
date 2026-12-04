
import sys
import os
from pathlib import Path

#sys.path.insert(0, str(Path.cwd().parent))

from load_data import load_data
from cleaning import clean_data
#from preprocessing import chronological_split
from train_model import train_model
#from evaluate import evaluate_model

import joblib


def main():
    ### Load and clean data
    df = load_data()
    df = clean_data(df)

    ### Training and Testing Split (80% temporally ordered)
    features = ['dev_description', 'decision']
    df = df[features].copy()

    print(df["dev_description"].dtype)


    split_idx = int(0.8 * len(df))
    df_train = df.iloc[:split_idx]
    df_test = df.iloc[split_idx:]

    model = train_model(df_train["dev_description"], df_train["decision"])
    #results = evaluate_model(model, df_test["dev_description"], df_test["decision"])


    path_to_models = os.path.dirname(os.getcwd())
    print(path_to_models)
    joblib.dump(model, path_to_models +"/planning_ML/models/planning_model.joblib")



if __name__ == "__main__":
    main()