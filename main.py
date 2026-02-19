import pandas as pd
import requests
import logging
import sys
import numpy as np

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    )



def extract_gdp_data():
    url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching data: {e}")
        return None

    tables = pd.read_html(response.text)

    df = tables[2]

    return df


def transform_data(df,top_n):

    df = df.iloc[:, [0, 2]]

    df.columns = ['Country', 'GDP (Billion USD)']
    df = df.iloc[1:top_n+1, :]

    df['GDP (Billion USD)'] = df['GDP (Billion USD)'].astype(str).str.replace(',', '').astype(int)

    df['GDP (Billion USD)'] = np.round(df['GDP (Billion USD)'], 2)

    df['GDP (Billion USD)']=df['GDP (Billion USD)'] /1000

    df['Country'] = df['Country'].str.replace(r"\[.*\]", "", regex=True)

    df = df.head(top_n)

    return df


def load_data(df):

    df.to_csv("top10_gdp.csv", index=False)

    logging.info("Data saved successfully")


def main():
    logging.info("Starting GDP data pipeline...")

    top_n = 10
    if len(sys.argv) > 1:
        try:
            top_n = int(sys.argv[1])
        except ValueError:
            logging.error("Please enter a valid number")
        return

    raw_data = extract_gdp_data()

    if raw_data is None:
        print("Data extraction failed")
        return

    clean_data = transform_data(raw_data,top_n)

    load_data(clean_data)

    logging.info("Pipeline finished successfully")



if __name__ == "__main__":
    main()
