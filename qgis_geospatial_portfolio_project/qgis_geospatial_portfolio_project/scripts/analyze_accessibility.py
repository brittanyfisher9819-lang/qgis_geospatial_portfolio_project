from pathlib import Path
import geopandas as gpd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

NEIGHBORHOODS = DATA_DIR / "neighborhoods.geojson"
SERVICES = DATA_DIR / "service_points.geojson"
STUDY_AREA = DATA_DIR / "study_area.geojson"
OUTPUT_NEIGHBORHOODS = RESULTS_DIR / "neighborhoods_accessibility.geojson"
OUTPUT_SUMMARY = RESULTS_DIR / "summary.md"

METRIC_CRS = "EPSG:3857"


def load_data():
    neighborhoods = gpd.read_file(NEIGHBORHOODS)
    services = gpd.read_file(SERVICES)
    study_area = gpd.read_file(STUDY_AREA)
    return neighborhoods, services, study_area


def compute_nearest_service(neighborhoods, services):
    neighborhoods = neighborhoods.to_crs(METRIC_CRS).copy()
    services = services.to_crs(METRIC_CRS).copy()

    neighborhoods["centroid"] = neighborhoods.geometry.centroid

    nearest_names = []
    nearest_distances_km = []

    for centroid in neighborhoods["centroid"]:
        distances = services.geometry.distance(centroid)
        nearest_idx = distances.idxmin()
        nearest_names.append(services.loc[nearest_idx, "service_name"])
        nearest_distances_km.append(round(distances.min() / 1000, 2))

    neighborhoods["nearest_service"] = nearest_names
    neighborhoods["nearest_km"] = nearest_distances_km
    neighborhoods["access_rank"] = neighborhoods["nearest_km"].rank(method="dense", ascending=False).astype(int)

    return neighborhoods.drop(columns=["centroid"])


def build_summary(neighborhoods):
    ranked = neighborhoods.sort_values("nearest_km", ascending=False)[
        ["name", "nearest_service", "nearest_km", "access_rank"]
    ]
    best_row = neighborhoods.sort_values("nearest_km", ascending=True).iloc[0]
    worst_row = neighborhoods.sort_values("nearest_km", ascending=False).iloc[0]
    avg_distance = round(neighborhoods["nearest_km"].mean(), 2)

    lines = [
        "# Accessibility Summary",
        "",
        f"- Average nearest-service distance: **{avg_distance} km**",
        f"- Best-served neighborhood: **{best_row['name']}** ({best_row['nearest_km']} km to {best_row['nearest_service']})",
        f"- Least-served neighborhood: **{worst_row['name']}** ({worst_row['nearest_km']} km to {worst_row['nearest_service']})",
        "",
        "## Neighborhood ranking",
        "",
        "| Neighborhood | Nearest service | Distance (km) | Rank |",
        "|---|---|---:|---:|",
    ]

    for _, row in ranked.iterrows():
        lines.append(
            f"| {row['name']} | {row['nearest_service']} | {row['nearest_km']} | {row['access_rank']} |"
        )

    return "\n".join(lines)


def main():
    neighborhoods, services, study_area = load_data()
    neighborhoods = neighborhoods[neighborhoods.intersects(study_area.unary_union)].copy()
    neighborhoods_with_access = compute_nearest_service(neighborhoods, services)

    OUTPUT_NEIGHBORHOODS.parent.mkdir(parents=True, exist_ok=True)
    neighborhoods_with_access.to_crs("EPSG:4326").to_file(OUTPUT_NEIGHBORHOODS, driver="GeoJSON")

    summary = build_summary(neighborhoods_with_access)
    OUTPUT_SUMMARY.write_text(summary, encoding="utf-8")

    print("Analysis complete.")
    print(f"GeoJSON written to: {OUTPUT_NEIGHBORHOODS}")
    print(f"Summary written to: {OUTPUT_SUMMARY}")


if __name__ == "__main__":
    main()
