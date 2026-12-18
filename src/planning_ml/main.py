from planning_ml.load_data import load_data
from planning_ml.cleaning import clean_data
from planning_ml.train_model import train_model
from planning_ml.config import MODEL_DIR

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

    joblib.dump(model, MODEL_DIR / "planning_model.joblib")



if __name__ == "__main__":
    main()