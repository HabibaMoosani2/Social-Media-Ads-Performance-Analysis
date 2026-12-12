
import csv

DATA_FILE = "marketing_campaign_sample_100.csv"

def load_data(filename=DATA_FILE):
    """Read the CSV file and return its rows and column names."""
    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            data = list(reader)
            columns = reader.fieldnames or []

        print("Dataset loaded successfully!")
        print("Total records:", len(data))
        print("Total columns:", len(columns))
        return data, columns

    except FileNotFoundError:
        print("ERROR: marketing_campaign_sample_100.csv was not found.")
        print("Keep the CSV file in the same folder as main.py.")
        raise

    except Exception as error:
        print("Error while reading the CSV:", error)
        raise
