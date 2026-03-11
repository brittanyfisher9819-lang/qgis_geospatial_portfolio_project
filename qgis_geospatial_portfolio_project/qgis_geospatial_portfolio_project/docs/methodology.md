# Methodology

## Objective

Estimate neighborhood-level accessibility to public services using centroid-to-nearest-point distance.

## Data layers

- **Study area**: polygon boundary defining the analysis extent
- **Neighborhoods**: five sample polygon features
- **Service points**: public service locations represented as points

## Workflow

1. Load GeoJSON layers.
2. Reproject from geographic coordinates to a metric CRS suitable for distance calculations.
3. Compute centroids for each neighborhood polygon.
4. Measure the distance from each centroid to the nearest service point.
5. Convert distances from meters to kilometers.
6. Rank neighborhoods by nearest-service distance.
7. Export results back to GeoJSON for QGIS visualization.

## Notes

This project uses sample data for portfolio purposes. In a real deployment, you would:

- verify CRS selection for the country or region
- use a routing network for travel-time analysis
- validate service point attributes
- compare Euclidean distance with road-network distance
