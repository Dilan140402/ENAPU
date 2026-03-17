import pandas as pd
import os

def extract_csv():

    folder = "csv_resultados"

    all_data = []

    for file in os.listdir(folder):

        if file.endswith(".csv"):

            path = os.path.join(folder, file)

            df = pd.read_csv(path)

            all_data.append(df)

    data = pd.concat(all_data, ignore_index=True)

    print("Extracción completada")

    return data