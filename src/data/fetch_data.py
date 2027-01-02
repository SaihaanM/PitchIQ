import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

import pandas as pd


BASE_URL = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
COMPETITIONS_URL = f"{BASE_URL}/competitions.json"
MATCHES_URL_TEMPLATE = f"{BASE_URL}/matches/{{competition_id}}/{{season_id}}.json"

#Fetch data from a given URL and return it as a pandas DataFrame
def fetch_data(url: str) -> pd.DataFrame:
    try:
        with urlopen(url, timeout=30) as response:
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

#Fecth competitions data from the StatsBomb API and return it as a pandas DataFrame
def fetch_competitions(endpoint: str = COMPETITIONS_URL) -> pd.DataFrame:
    data = fetch_data(endpoint)
    return pd.DataFrame(data)

#Filter the competition data based on the competition name and gender, returning a pandas DataFrame with the filtered results
def filter_competitions(competitions: pd.DataFrame, competitions_name: str, gender: str) -> pd.DataFrame:
    filtered_competitions = competitions[
        (competitions["competition_name"].str.lower() == competitions_name.lower()) &
        (competitions["competition_gender"].str.lower() == gender.lower())
    ]
    return filtered_competitions.reset_index(drop=True)

#Retrieve match data for a specific competition and season, returning it as a pandas DataFrame
def fetch_matches(competition_id: int, season_id: int) -> pd.DataFrame:
    url = MATCHES_URL_TEMPLATE.format(competition_id=competition_id, season_id=season_id)
    return fetch_data(url)

if __name__ == "__main__":
    competitions = fetch_competitions()

    world_cups = filter_competitions(
        competitions,
        "FIFA World Cup",
        "male"
    )

    matches = fetch_matches(43, 106)
    assert matches["match_id"].notna().all()
    assert matches["match_id"].is_unique
    print(matches.head())
    print(matches.columns.tolist())
    print(matches.shape)

    print(json.dumps(matches["home_team"].iloc[0], indent=4))
    print(json.dumps(matches["away_team"].iloc[0], indent=4))
    print(json.dumps(matches["competition_stage"].iloc[0], indent=4))
    