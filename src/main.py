from src.load_data import load_data
from src.clean_data import clean_data
from src.preprocessing import chronological_split
from src.train import train_model
from src.evaluate import evaluate_model

import joblib


def main():

    df = load_data("data/planning.db")
    df = clean_data(df)

    train, test = chronological_split(df)

    model = train_model(
        train["dev_description"],
        train["decision"]
    )

    results = evaluate_model(
        model,
        test["dev_description"],
        test["decision"]
    )

    print(results)

    joblib.dump(model, "models/planning_model.joblib")


if __name__ == "__main__":
    main()