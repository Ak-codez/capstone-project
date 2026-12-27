
# Cosmic Atlas — Data Sources and Methods

## 1. Overview

The Cosmic Atlas catalogue contains 30 astronomical objects across four categories:
- Stars
- Galaxies
- Nebulae
- Exoplanets

The catalogue is intended for educational exploration and is not a precision astronomical database.

## 2. Data fields

| Field | Description |
|---|---|
| id | Unique identifier for each object |
| name | Common or recognised object name |
| type | Astronomical object category |
| distance_ly | Approximate distance in light-years |
| description | Short educational description |
| constellation | Associated constellation |
| ra | Right ascension, in hours |
| dec | Declination, in degrees |
| interesting_fact | Additional educational information |
| source | Reference URL |

## 3. Coordinate conventions

Right ascension is recorded in hours, from 0 to less than 24.

Declination is recorded in degrees, from -90 to +90.

For exoplanets, the coordinates refer to their host stars rather than the planets themselves.

The Sun's coordinates are placeholders and are excluded from the simplified sky map.

## 4. Data limitations

- Distances and coordinates may be approximate.
- Some source URLs currently point to general astronomy databases or information pages.
- Different astronomical references may report slightly different measurements.
- The catalogue is not intended for precision navigation or real-time sky positioning.

## 5. Validation

The catalogue has been checked programmatically for:
- Duplicate object IDs
- Missing fields
- Invalid right ascension values
- Invalid declination values
- Missing or non-positive distances

The latest structural validation confirmed 30 objects and no errors in these checks.

## 6. Future improvements

- Replace generic source links with object-specific references.
- Verify distances and coordinates against reliable astronomical databases.
- Record the date on which data was retrieved.
- Document uncertainties where appropriate.
