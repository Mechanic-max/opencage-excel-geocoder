# OpenCage Excel Geocoder

A Python batch geocoding utility that scans a folder of Excel workbooks, detects rows missing `Latitude` or `Longitude` values, resolves coordinates via the **OpenCage Geocoding API**, and writes updated workbooks.

> **Archived Portfolio Project:** OpenCage API plans, rate limits, and SDK interfaces may change over time. Bring your own OpenCage API key via environment variables.

## Features & Workflow

1. Loads `OPENCAGE_API_KEY` (required) and `INPUT_FOLDER` (defaults to `input`) from environment variables / `.env`.
2. Iterates over all `.xlsx` workbooks in the input directory (skipping already-generated `updated_*.xlsx` outputs).
3. Checks each row for missing `Latitude` or `Longitude` values and geocodes the `Address` column via `opencage.geocoder.OpenCageGeocode`.
4. Saves each enriched spreadsheet to `updated_<filename>.xlsx` in the same folder without overwriting the original file.

## Project Structure

```text
opencage-excel-geocoder/
├── geocode_excel.py
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

## Tech Stack

- **Python 3.9+**
- **OpenCage Python SDK (`opencage`)** – Forward geocoding API client
- **Pandas & OpenPyXL** – Excel workbook reading and writing
- **python-dotenv** – Environment variable configuration

## Setup & Usage

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Configure your environment:

   ```bash
   cp .env.example .env
   # Edit .env and set OPENCAGE_API_KEY and INPUT_FOLDER
   ```

3. Place `.xlsx` files containing `Address`, `Latitude`, and `Longitude` columns inside `INPUT_FOLDER` (default: `input/`), then run:

   ```bash
   python geocode_excel.py
   ```

## Disclaimer

This repository is provided strictly for educational and portfolio demonstration purposes. Ensure your usage complies with OpenCage's API terms of service and rate limits.
