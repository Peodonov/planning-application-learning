
import pandas as pd
import requests
from pathlib import Path



### Function to load csv file from data folder. Eventually, this will be replaced with a function to download updated data.

def load_data():
    ### Root is the path to the planning_ML folder, CSV_PATH is the path to the planning applications csv file
    ROOT = Path().resolve().parents[0]


    print(ROOT)
    CSV_PATH = ROOT /"planning_ML" / "data" / "irish_planning_applications.csv"
    
    df = pd.read_csv(CSV_PATH)
    return df


    # url = ""

    # response = requests.get(url)

    # # Check if the request was successful (status code 200)
    # if response.status_code == 200:
    #     # Save the content of the response to a local CSV file
    #     with open("downloaded_data.csv", "wb") as f:
    #         f.write(response.content)
    #     print("CSV file downloaded successfully")
    # else:
    #     print("Failed to download CSV file. Status code:", response.status_code)

    # # Read the CSV file into a Pandas DataFrame
    # df = pd.read_csv("downloaded_data.csv")
