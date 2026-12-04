
import pandas as pd


def chrono_split(df):
    split_idx = int(0.8 * len(df_1))

    df_training = df_1.iloc[:split_idx].copy()
    df_test = df_1.iloc[split_idx:].copy()


    # df_training_Y = df_training["decision"]
    # df_training_X = df_training.drop(columns = ["decision"])

    # df_test_Y = df_test["decision"]
    # df_test_X = df_test.drop(columns = ["decision"])

return df_training, df_test