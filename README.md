# Country Info Library

A reusable Python package containing **60 country records** with ISO alpha-2
and alpha-3 codes, international calling codes, capitals, continents, currencies,
capital-city coordinates, and approximate country-centre coordinates.

## Coordinate accuracy
Capital coordinates are approximate city reference points. Country-centre coordinates
are approximate reference points, not guaranteed official polygon centroids. Verify
coordinates against authoritative geographic data before navigation, surveying, or
other high-precision use. Country codes, calling codes, and currencies should also
be reviewed against current authoritative references before production deployment.

## Install for development (Windows)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

## Usage
```python
from country_info_library import (
    get_country_by_name, get_country_by_code,
    get_country_location, get_countries_by_continent,
)

india = get_country_by_name("India")
print(india["iso3_code"])  # IND
print(get_country_by_code("US")["country_name"])  # United States
print(get_country_location("India", location_type="capital"))
print(get_country_location("India", location_type="center"))
print(len(get_countries_by_continent("Asia")))
```

## Functions
- `get_all_countries()`
- `get_country_by_name(name)`
- `get_country_by_code(code)` — ISO alpha-2
- `get_country_by_iso3(code)` — ISO alpha-3
- `get_countries_by_continent(continent)`
- `get_country_location(name, location_type="capital"|"center")`
- `get_country_phone_code(name)`
- `get_country_currency(name)`

Unknown country lookups return `None`. An invalid `location_type` raises `ValueError`.

## Tests and wheel build
```bash
pytest -v
python -m build
```
