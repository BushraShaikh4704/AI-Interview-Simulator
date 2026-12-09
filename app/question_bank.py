from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "interview_dataset.csv"

df = pd.read_csv(DATA_PATH)

def get_questions(domain, topic, difficulty):

    filtered_questions = df.loc[
        (df['domain'] == domain) &
        (df['topic'] == topic) &
        (df['difficulty'] == difficulty)
    ]

    if filtered_questions.empty:
        print("No matching questions found.")
    else:
        print("Questions found successfully.")

    return filtered_questions