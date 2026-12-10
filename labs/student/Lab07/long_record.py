"""Read the full Nevada Geodetic Laboratory daily position file for POMM."""

import pandas as pd

from station_offset import AFTER_DATE, BEFORE_DATE, EVENT_DATE, LAB_DIR
from station_offset import estimate_offset, plot_time_series


INPUT_PATH = LAB_DIR / "data" / "POMM.NA.tenv3"
RESULTS_DIR = LAB_DIR / "results"
REFERENCE_DATE = "2004-09-27"
ZOOM_START = "2004-07-01"
ZOOM_END = "2006-12-31"

# These are the character slices in the POMM tenv3 data lines.
# A slice such as (23, 28) includes character 23 and stops before 28.
COLSPECS = [(0, 4), (23, 28), (36, 42), (43, 49), (50, 59), (60, 69), (70, 79)]
FIELD_NAMES = [
    "station_id", "mjd", "reference_lon", "east_base_m", "east_part_m",
    "north_base_m", "north_part_m",
]


def read_tenv3(input_path):
    """Read the selected fields and add a calendar date column."""
    # D1
    daily = pd.read_fwf(input_path, colspecs=COLSPECS, names=FIELD_NAMES, skiprows=1)
    daily["date"] = pd.to_datetime(daily["mjd"], unit="D", origin="1858-11-17")
    daily = daily.sort_values("date").reset_index(drop=True)
    return daily


def relative_positions(daily, reference_date):
    """Return date, east_mm, and north_mm relative to the chosen day."""
    positions = daily.copy()
    # D2
    positions["east_m"] = positions["east_base_m"] + positions["east_part_m"]
    positions["north_m"] = positions["north_base_m"] + positions["north_part_m"]

    reference = positions.loc[positions["date"] == pd.Timestamp(reference_date)]
    reference_row = reference.iloc[0]

    positions["east_mm"] = (positions["east_m"] - reference_row["east_m"]) * 1000.0
    positions["north_mm"] = (positions["north_m"] - reference_row["north_m"]) * 1000.0
    return positions[["date", "east_mm", "north_mm"]]


def main():
    if not INPUT_PATH.is_file():
        raise SystemExit("Save the full POMM.NA.tenv3 download in data/ first.")

    daily = read_tenv3(INPUT_PATH)
    if daily.empty:
        print("Complete D1 to read the daily solutions.")
        return
    print(f"Read {len(daily)} daily solutions.")
    print(daily.head(3).to_string(index=False))
    print(f"Full record: {daily['date'].min():%Y-%m-%d} to {daily['date'].max():%Y-%m-%d}")

    positions = relative_positions(daily, REFERENCE_DATE)
    if positions.empty:
        print("Complete D2 to calculate positions relative to the reference day.")
        return

    RESULTS_DIR.mkdir(exist_ok=True)
    plot_time_series(
        positions, "POMM", EVENT_DATE, RESULTS_DIR / "POMM_full.png",
        reference_date=REFERENCE_DATE,
    )

    # D3
    zoom = positions.loc[
        positions["date"].between(pd.Timestamp(ZOOM_START), pd.Timestamp(ZOOM_END))
    ]
    if zoom.empty:
        print("Complete D3 to plot the earthquake window.")
        return
    plot_time_series(
        zoom, "POMM", EVENT_DATE, RESULTS_DIR / "POMM_zoom.png",
        reference_date=REFERENCE_DATE,
    )

    # D4
    zoom.to_csv(RESULTS_DIR / "POMM_zoom.csv", index=False)

    east_offset, north_offset = estimate_offset(zoom, BEFORE_DATE, AFTER_DATE)
    print(f"Estimated offset: east = {east_offset:.2f} mm, north = {north_offset:.2f} mm")


if __name__ == "__main__":
    main()
