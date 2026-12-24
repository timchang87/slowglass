from requests import get
from .config import config


def main() -> None:
    FILING_LIST_URL=f"{config.edgar_api_url}/submissions/"
    headers={"User-Agent": "Morsel/0.1.0 timchang87@gmail.com"}
    filing_list_json=get(f"{FILING_LIST_URL}{config.edgar_cik_nvidia}.json", headers=headers)
    print(filing_list_json.json())
