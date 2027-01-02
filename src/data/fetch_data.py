import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

import pandas as pd


BASE_URL = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
COMPETITIONS_URL = f"{BASE_URL}/competitions.json"

#Fecth competitions data from the StatsBomb API and return it as a pandas DataFrame
def fetch_competitions(endpoint: str = COMPETITIONS_URL) -> pd.DataFrame:

    try:
        with urlopen(endpoint, timeout=30) as response:
            data = json.load(response)

    except HTTPError as error:
        raise RuntimeError(
            f"HTTP error {error.code}: {error.reason}"
        ) from error

    except URLError as error:
        raise RuntimeError(
            f"Connection error: {error.reason}"
        ) from error

    except TimeoutError as error:
        raise RuntimeError("Request timed out.") from error

    except json.JSONDecodeError as error:
        raise ValueError("Invalid JSON response.") from error

    return pd.DataFrame(data)

#Filter the competition data based on the competition name and gender, returning a pandas DataFrame with the filtered results
def filter_competitions(competitions: pd.DataFrame, competitions_name: str, gender: str) -> pd.DataFrame:
    filtered_competitions = competitions[
        (competitions["competition_name"].str.lower() == competitions_name.lower()) &
        (competitions["competition_gender"].str.lower() == gender.lower())
    ]
    return filtered_competitions.reset_index(drop=True)


if __name__ == "__main__":
    competitions = fetch_competitions()

    world_cups = filter_competitions(
        competitions,
        "FIFA World Cup",
        "male"
    )

    print(world_cups[
        ["competition_id", "season_id",
         "competition_name", "season_name"]
    ])