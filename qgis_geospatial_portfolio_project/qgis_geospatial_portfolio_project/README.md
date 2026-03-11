# QGIS Geospatial Portfolio Project: Urban Service Accessibility Analysis

A portfolio-ready geospatial analysis project that demonstrates a practical GIS workflow using **QGIS-compatible GeoJSON data**, **Python/GeoPandas**, and a clean project structure.

## Project summary

This project measures how accessible public service locations are from neighborhood centroids inside a study area. It is designed to showcase common GIS skills that recruiters expect to see:

- geospatial data preparation
- coordinate reference system awareness
- point-to-point distance analysis
- thematic mapping outputs
- reproducible project structure
- documentation suitable for GitHub

## Repository structure

```text
qgis_geospatial_portfolio_project/
├── data/
│   ├── study_area.geojson
│   ├── neighborhoods.geojson
│   └── service_points.geojson
├── docs/
│   └── methodology.md
├── results/
│   └── summary.md
├── scripts/
│   └── analyze_accessibility.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Tools used

- QGIS
- Python 3
- GeoPandas
- Shapely
- PyProj
- Pandas

## How to use this project in QGIS

1. Open **QGIS**.
2. Add these layers from the `data/` folder:
   - `study_area.geojson`
   - `neighborhoods.geojson`
   - `service_points.geojson`
3. Run the Python script to generate accessibility fields.
4. Style the neighborhood layer by the `nearest_km` field.
5. Export a layout map showing the study area, neighborhoods, and service points.

## How to run the analysis

```bash
pip install -r requirements.txt
python scripts/analyze_accessibility.py
```

The script will:

- load the sample datasets
- project them to a metric CRS
- calculate the nearest service point for each neighborhood centroid
- write an updated GeoJSON with accessibility fields
- create a markdown summary in `results/summary.md`

## Example analysis question

Which neighborhoods are farthest from the nearest public service point, and which appear best served?

## Suggested GitHub description

Portfolio GIS project analyzing urban service accessibility with QGIS, GeoPandas, and sample GeoJSON data.

## Suggested GitHub tags

`gis` `qgis` `geospatial` `geopandas` `spatial-analysis` `geojson` `python`

## Customization ideas

To make it feel more personal, replace the sample data with real locations such as:

- health facilities
- schools
- water access points
- emergency services
- public transport stops
