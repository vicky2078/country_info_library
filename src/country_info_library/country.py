"""Typed country lookup functions."""
import json
from functools import lru_cache
from importlib.resources import files
from typing import TypedDict

class Country(TypedDict):
    country_name: str
    country_code: str
    iso3_code: str
    phone_code: str
    capital: str
    continent: str
    currency: str
    capital_latitude: float
    capital_longitude: float
    center_latitude: float
    center_longitude: float

class Location(TypedDict):
    latitude: float
    longitude: float

@lru_cache(maxsize=1)
def _load_countries() -> list[Country]:
    path = files("country_info_library").joinpath("data/countries.json")
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

def get_all_countries() -> list[Country]:
    """Return all country records."""
    return list(_load_countries())

def get_country_by_name(name: str) -> Country | None:
    """Find a country by name, case-insensitively."""
    key = name.strip().casefold()
    return next((c for c in _load_countries() if c["country_name"].casefold() == key), None)

def get_country_by_code(code: str) -> Country | None:
    """Find a country by ISO 3166-1 alpha-2 code."""
    key = code.strip().upper()
    return next((c for c in _load_countries() if c["country_code"] == key), None)

def get_country_by_iso3(code: str) -> Country | None:
    """Find a country by ISO 3166-1 alpha-3 code."""
    key = code.strip().upper()
    return next((c for c in _load_countries() if c["iso3_code"] == key), None)

def get_countries_by_continent(continent: str) -> list[Country]:
    """Return countries matching a continent label."""
    key = continent.strip().casefold()
    return [c for c in _load_countries() if c["continent"].casefold() == key]

def get_country_location(name: str, *, location_type: str = "capital") -> Location | None:
    """Return capital or approximate country-centre coordinates."""
    country = get_country_by_name(name)
    if country is None:
        return None
    if location_type == "capital":
        return {"latitude": country["capital_latitude"], "longitude": country["capital_longitude"]}
    if location_type == "center":
        return {"latitude": country["center_latitude"], "longitude": country["center_longitude"]}
    raise ValueError("location_type must be 'capital' or 'center'")

def get_country_phone_code(name: str) -> str | None:
    country = get_country_by_name(name)
    return country["phone_code"] if country else None

def get_country_currency(name: str) -> str | None:
    country = get_country_by_name(name)
    return country["currency"] if country else None
