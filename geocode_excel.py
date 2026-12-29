import os
from dotenv import load_dotenv
from opencage.geocoder import OpenCageGeocode
import pandas as pd

load_dotenv()


def get_lat_long(geocoder, address):
    """Resolve an address string to (latitude, longitude) using OpenCage."""
    try:
        result = geocoder.geocode(address)
        if result and result[0].get("geometry"):
            geometry = result[0]["geometry"]
            return geometry["lat"], geometry["lng"]
    except Exception as exc:
        print(f"Geocoding error for '{address}': {exc}")
    return None


def process_excel_folder(api_key, folder_path):
    """Fill missing Latitude/Longitude cells across all Excel files in folder_path."""
    if not os.path.isdir(folder_path):
        raise FileNotFoundError(
            f"Input folder '{folder_path}' does not exist. "
            "Set INPUT_FOLDER in your environment or create the directory."
        )

    geocoder = OpenCageGeocode(api_key)

    for filename in os.listdir(folder_path):
        if not filename.endswith(".xlsx") or filename.startswith("updated_"):
            continue

        file_path = os.path.join(folder_path, filename)
        print(f"Processing: {file_path}")
        df = pd.read_excel(file_path)

        for index, row in df.iterrows():
            if pd.isnull(row["Latitude"]) or pd.isnull(row["Longitude"]):
                address = row["Address"]
                if pd.isnull(address) or not str(address).strip():
                    continue
                coordinates = get_lat_long(geocoder, str(address).strip())
                if coordinates:
                    df.at[index, "Latitude"] = coordinates[0]
                    df.at[index, "Longitude"] = coordinates[1]

        updated_file_path = os.path.join(folder_path, f"updated_{filename}")
        df.to_excel(updated_file_path, index=False)
        print(f"Saved geocoded workbook: {updated_file_path}")


def main():
    api_key = os.getenv("OPENCAGE_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENCAGE_API_KEY environment variable is not set. "
            "Copy .env.example to .env and provide a valid OpenCage API key."
        )

    folder_path = os.getenv("INPUT_FOLDER", "input")
    process_excel_folder(api_key, folder_path)


if __name__ == "__main__":
    main()
