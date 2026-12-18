
from planning_ml.load_data import load_data
from planning_ml.cleaning import clean_data
from planning_ml.train_model import train_model_reg
from planning_ml.config import MODEL_DIR


import joblib
import pandas as pd


def main():
    ### Load and clean data
    df = load_data()
    df = clean_data(df)

    features = ['dev_description', 'received_date', 'decision_date']
    df = df[features].copy()
    df['wait_time'] = (pd.to_datetime(df['decision_date']) - pd.to_datetime(df['received_date'])).dt.days
    df.drop(columns=['received_date', 'decision_date'], inplace=True)

    ### Training and Testing Split (80% temporally ordered)
    split_idx = int(0.8 * len(df))
    df_train = df.iloc[:split_idx]
    df_test = df.iloc[split_idx:]

    model = train_model_reg(df_train["dev_description"], df_train["wait_time"])
    joblib.dump(model, MODEL_DIR / "planning_model_reg.joblib")



if __name__ == "__main__":
    main()