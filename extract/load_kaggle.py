import pandas as pd
import os

def load_kaggle_dataset():

    file_path = os.path.join("data", "raw", "jobs_raw.csv")
    df = pd.read_csv(file_path)

    print("Kaggle dataset loaded successfully!")
    print("Rows:", df.shape[0], "Columns:", df.shape[1])
    return df
if __name__ == "__main__":
    load_kaggle_dataset()
