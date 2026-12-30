import pytest
from country_info_library import (
    get_all_countries, get_country_by_name, get_country_by_code,
    get_country_by_iso3, get_countries_by_continent, get_country_location,
    get_country_phone_code, get_country_currency,
)

def test_dataset_has_at_least_50_countries():
    assert len(get_all_countries()) >= 50

def test_find_country_by_name():
    assert get_country_by_name("india")["country_code"] == "IN"

def test_find_country_by_iso2():
    assert get_country_by_code("in")["country_name"] == "India"

def test_find_country_by_iso3():
    assert get_country_by_iso3("ind")["country_name"] == "India"

def test_unknown_country_returns_none():
    assert get_country_by_name("Atlantis") is None

def test_filter_by_continent():
    asia = get_countries_by_continent("Asia")
    assert asia and all(c["continent"] == "Asia" for c in asia)

def test_capital_coordinates():
    assert get_country_location("India") == {"latitude": 28.6139, "longitude": 77.209}

def test_country_center_coordinates():
    center = get_country_location("India", location_type="center")
    assert center is not None
    assert -90 <= center["latitude"] <= 90
    assert -180 <= center["longitude"] <= 180

def test_invalid_location_type():
    with pytest.raises(ValueError):
        get_country_location("India", location_type="city")

def test_phone_and_currency():
    assert get_country_phone_code("India") == "+91"
    assert get_country_currency("India") == "INR"
