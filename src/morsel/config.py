"""All environment-driven settings live here. Read them from `config`, never from os.environ."""

import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


def _required(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name} (set it in .env)")
    return value


@dataclass(frozen=True)
class Config:
    edgar_api_url: str
    edgar_cik_nvidia: str


config = Config(
    edgar_api_url=_required("EDGAR_API_URL"),
    edgar_cik_nvidia=_required("EDGAR_CIK_NVIDIA"),
)
