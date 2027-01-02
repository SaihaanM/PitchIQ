import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

import pandas as pd


BASE_URL = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
COMPETITIONS_URL = f"{BASE_URL}/competitions.json"

#Get competition data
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